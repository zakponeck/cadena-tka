"""Lógica pura del juego Cadena TKA (sin Discord, testeable).

Reglas:
- La palabra debe empezar con la última letra de la anterior.
- Sin repetir palabras dentro de la misma cadena.
- El mismo usuario no puede jugar dos veces seguidas.
- Longitud mínima configurable (defecto 3).
- Validación contra diccionario real: palabras inventadas no cuentan.
- Normalización: minúsculas y sin acentos (á=a, ż=z, ł=l...),
  pero la ñ española se mantiene distinta de la n.
- Modo estricto opcional por canal: un error rompe la cadena.
  Sin modo estricto, el error solo se marca y la cadena sigue.
- Puntos: 1 punto por letra; +5 de bonificación si la palabra
  tiene 8 o más letras.
"""
import os
import random
import unicodedata
from dataclasses import dataclass, field

IDIOMAS_DISPONIBLES = ("es", "en", "pl")
LONGITUD_MINIMA_DEFECTO = 3

# Letras que no se descomponen con NFD y hay que mapear a mano.
_MAPA_MANUAL = {
    "ł": "l", "đ": "d", "ø": "o", "æ": "ae", "ß": "ss",
    "œ": "oe", "ð": "d", "þ": "th",
}
_PLACEHOLDER_ENE = "\ue000"  # protege la ñ durante la normalización


def normalizar(texto: str) -> str:
    """Minúsculas, sin acentos ni diacríticos; la ñ se conserva."""
    t = texto.strip().lower().replace("ñ", _PLACEHOLDER_ENE)
    for origen, destino in _MAPA_MANUAL.items():
        t = t.replace(origen, destino)
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return t.replace(_PLACEHOLDER_ENE, "ñ")


def es_palabra_simple(texto: str) -> bool:
    """True si el texto es una sola palabra de solo letras."""
    t = texto.strip()
    return bool(t) and " " not in t and t.isalpha()


class Diccionario:
    """Conjunto de palabras normalizadas de un idioma."""

    def __init__(self, idioma: str, palabras):
        self.idioma = idioma
        self.palabras = {normalizar(p) for p in palabras if p.strip()}
        self._lista = sorted(self.palabras)

    @classmethod
    def desde_archivo(cls, idioma: str, ruta: str) -> "Diccionario":
        with open(ruta, encoding="utf-8") as f:
            return cls(idioma, f.read().splitlines())

    def contiene(self, palabra_normalizada: str) -> bool:
        return palabra_normalizada in self.palabras

    def palabra_aleatoria(self, longitud_minima: int = 4) -> str:
        candidatas = [p for p in self._lista if len(p) >= longitud_minima]
        return random.choice(candidatas or self._lista)

    def __len__(self):
        return len(self.palabras)


def cargar_diccionarios(carpeta_data: str) -> dict:
    """Carga un diccionario por cada data/<idioma>.txt que exista.

    Para agregar un idioma nuevo basta dejar su lista en data/
    y añadir su código a IDIOMAS_DISPONIBLES.
    """
    diccionarios = {}
    for idioma in IDIOMAS_DISPONIBLES:
        ruta = os.path.join(carpeta_data, f"{idioma}.txt")
        if os.path.exists(ruta):
            diccionarios[idioma] = Diccionario.desde_archivo(idioma, ruta)
    return diccionarios


@dataclass
class EstadoCanal:
    idiomas: list = field(default_factory=lambda: ["es"])
    estricto: bool = False
    longitud_minima: int = LONGITUD_MINIMA_DEFECTO
    cadena: list = field(default_factory=list)  # palabras normalizadas
    ultimo_usuario: int = None
    record: int = 0  # cadena más larga lograda en este canal

    @property
    def longitud_cadena(self) -> int:
        return len(self.cadena)

    @property
    def ultima_letra(self):
        return self.cadena[-1][-1] if self.cadena else None

    def reiniciar_cadena(self):
        self.cadena = []
        self.ultimo_usuario = None

    def a_dict(self) -> dict:
        return {
            "idiomas": self.idiomas,
            "estricto": self.estricto,
            "longitud_minima": self.longitud_minima,
            "cadena": self.cadena,
            "ultimo_usuario": self.ultimo_usuario,
            "record": self.record,
        }

    @classmethod
    def desde_dict(cls, datos: dict) -> "EstadoCanal":
        return cls(
            idiomas=list(datos.get("idiomas", ["es"])),
            estricto=bool(datos.get("estricto", False)),
            longitud_minima=int(datos.get("longitud_minima", LONGITUD_MINIMA_DEFECTO)),
            cadena=list(datos.get("cadena", [])),
            ultimo_usuario=datos.get("ultimo_usuario"),
            record=int(datos.get("record", 0)),
        )


@dataclass
class EstadisticasUsuario:
    puntos: int = 0
    aciertos: int = 0
    errores: int = 0
    racha_actual: int = 0       # aciertos seguidos sin error
    mejor_racha: int = 0

    def a_dict(self) -> dict:
        return vars(self).copy()

    @classmethod
    def desde_dict(cls, datos: dict) -> "EstadisticasUsuario":
        return cls(**{k: int(datos.get(k, 0)) for k in
                      ("puntos", "aciertos", "errores", "racha_actual", "mejor_racha")})


@dataclass
class ResultadoJugada:
    valida: bool
    motivo: str = ""            # código de error si no es válida
    palabra: str = ""           # palabra normalizada
    puntos: int = 0
    longitud_cadena: int = 0
    nuevo_record: bool = False
    cadena_rota: bool = False   # solo en modo estricto
    letra_esperada: str = ""


def puntos_por_palabra(palabra_normalizada: str) -> int:
    puntos = len(palabra_normalizada)
    if len(palabra_normalizada) >= 8:
        puntos += 5
    return puntos


def procesar_jugada(estado: EstadoCanal, usuario_id: int, texto: str,
                    diccionarios: dict, estadisticas: EstadisticasUsuario) -> ResultadoJugada:
    """Valida una jugada y actualiza estado y estadísticas.

    Motivos de error: no_es_palabra, muy_corta, turno_repetido,
    letra_incorrecta, repetida, no_diccionario.
    """
    palabra = normalizar(texto)

    def error(motivo, letra_esperada=""):
        estadisticas.errores += 1
        estadisticas.racha_actual = 0
        rota = False
        if estado.estricto and estado.cadena:
            estado.reiniciar_cadena()
            rota = True
        return ResultadoJugada(
            valida=False, motivo=motivo, palabra=palabra,
            longitud_cadena=estado.longitud_cadena,
            cadena_rota=rota, letra_esperada=letra_esperada,
        )

    if not es_palabra_simple(texto):
        return error("no_es_palabra")
    if len(palabra) < estado.longitud_minima:
        return error("muy_corta")
    if estado.ultimo_usuario == usuario_id and estado.cadena:
        return error("turno_repetido")
    if estado.cadena and palabra[0] != estado.ultima_letra:
        return error("letra_incorrecta", letra_esperada=estado.ultima_letra)
    if palabra in estado.cadena:
        return error("repetida")
    if not any(diccionarios[i].contiene(palabra)
               for i in estado.idiomas if i in diccionarios):
        return error("no_diccionario")

    # Jugada válida
    estado.cadena.append(palabra)
    estado.ultimo_usuario = usuario_id
    puntos = puntos_por_palabra(palabra)
    estadisticas.puntos += puntos
    estadisticas.aciertos += 1
    estadisticas.racha_actual += 1
    estadisticas.mejor_racha = max(estadisticas.mejor_racha,
                                   estadisticas.racha_actual)
    nuevo_record = estado.longitud_cadena > estado.record
    if nuevo_record:
        estado.record = estado.longitud_cadena
    return ResultadoJugada(
        valida=True, palabra=palabra, puntos=puntos,
        longitud_cadena=estado.longitud_cadena, nuevo_record=nuevo_record,
    )
