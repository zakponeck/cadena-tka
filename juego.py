"""Lógica pura del juego Cadena TKA (sin Discord, testeable).

Un solo canal de juego acepta por defecto 12 idiomas mezclados
(es, en, pl, ro, fr, de, pt, it, nl, tr, ru, uk) en la misma
cadena: una palabra es válida si está en
cualquiera de los diccionarios habilitados del canal. Cada jugador
puede elegir su idioma de respuesta (/cadena mi-idioma); si no
eligió, el bot responde en el idioma del diccionario donde encajó
su palabra (si encaja en varios, en el idioma por defecto del
canal: español).

Reglas:
- La palabra debe empezar con la última letra de la anterior.
- Sin repetir palabras dentro de la misma cadena.
- El mismo usuario no puede jugar dos veces seguidas.
- Longitud mínima configurable (defecto 3).
- Validación contra diccionario real: palabras inventadas no cuentan.
- Normalización: minúsculas y sin acentos/diacríticos (á=a, ż=z,
  ł=l, ş=s, ğ=g, ı=i...), pero la ñ española se mantiene distinta
  de la n y el cirílico (ru/uk) se mantiene tal cual.
- Modo estricto opcional por canal: un error rompe la cadena.
  Sin modo estricto, el error solo se marca y la cadena sigue.
- Puntos: 1 punto por letra; +5 de bonificación si la palabra
  tiene 8 o más letras.
"""
import os
import random
import unicodedata
from dataclasses import dataclass, field

IDIOMAS_DISPONIBLES = ("es", "en", "pl", "ro", "fr", "de",
                       "pt", "it", "nl", "tr", "ru", "uk")
# Un solo canal, idiomas mezclados: por defecto todos juntos.
IDIOMAS_DEFECTO = list(IDIOMAS_DISPONIBLES)
IDIOMA_DEFECTO_CANAL = "es"
LONGITUD_MINIMA_DEFECTO = 3

# Letras que no se descomponen con NFD y hay que mapear a mano.
_MAPA_MANUAL = {
    "ł": "l", "đ": "d", "ø": "o", "æ": "ae", "ß": "ss",
    "œ": "oe", "ð": "d", "þ": "th",
    "ı": "i", "ş": "s", "ğ": "g",  # turco (ş/ğ también vía NFD)
}
# Letras que se conservan tal cual: la ñ y el cirílico con diacrítico
# (ё, й, ї se descompondrían con NFD y se confundirían con е, и, і).
_PROTEGIDAS = {"ñ": "\ue000", "ё": "\ue001", "й": "\ue002", "ї": "\ue003"}


def normalizar(texto: str) -> str:
    """Minúsculas, sin acentos ni diacríticos; ñ y cirílico se conservan."""
    t = texto.strip().lower()
    for letra, placeholder in _PROTEGIDAS.items():
        t = t.replace(letra, placeholder)
    for origen, destino in _MAPA_MANUAL.items():
        t = t.replace(origen, destino)
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    for letra, placeholder in _PROTEGIDAS.items():
        t = t.replace(placeholder, letra)
    return t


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
    idiomas: list = field(default_factory=lambda: list(IDIOMAS_DEFECTO))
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

    @property
    def idioma_defecto(self) -> str:
        """Idioma por defecto del canal: español si está habilitado."""
        if IDIOMA_DEFECTO_CANAL in self.idiomas:
            return IDIOMA_DEFECTO_CANAL
        return self.idiomas[0] if self.idiomas else IDIOMA_DEFECTO_CANAL

    @classmethod
    def desde_dict(cls, datos: dict) -> "EstadoCanal":
        return cls(
            idiomas=list(datos.get("idiomas") or IDIOMAS_DEFECTO),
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
    idioma_respuesta: str = ""  # elección personal (es/en/pl); "" = automático

    def a_dict(self) -> dict:
        return vars(self).copy()

    @classmethod
    def desde_dict(cls, datos: dict) -> "EstadisticasUsuario":
        stats = cls(**{k: int(datos.get(k, 0)) for k in
                       ("puntos", "aciertos", "errores", "racha_actual", "mejor_racha")})
        idioma = datos.get("idioma_respuesta", "")
        stats.idioma_respuesta = idioma if idioma in IDIOMAS_DISPONIBLES else ""
        return stats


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
    idioma_palabra: str = ""    # diccionario donde encajó la palabra


def detectar_idioma_palabra(palabra_normalizada: str, estado: EstadoCanal,
                            diccionarios: dict) -> str:
    """Idioma del diccionario habilitado donde encaja la palabra.

    Si encaja en varios, devuelve el idioma por defecto del canal.
    Si no encaja en ninguno, devuelve "".
    """
    coincidencias = [i for i in estado.idiomas
                     if i in diccionarios
                     and diccionarios[i].contiene(palabra_normalizada)]
    if not coincidencias:
        return ""
    if len(coincidencias) == 1:
        return coincidencias[0]
    return estado.idioma_defecto


def idioma_respuesta_para(estadisticas: EstadisticasUsuario,
                          estado: EstadoCanal,
                          idioma_palabra: str = "") -> str:
    """Idioma en que el bot responde a este jugador.

    Prioridad: su elección personal (/cadena mi-idioma); si no
    eligió, el idioma de su palabra; si tampoco, el defecto del canal.
    """
    if estadisticas.idioma_respuesta in IDIOMAS_DISPONIBLES:
        return estadisticas.idioma_respuesta
    if idioma_palabra in IDIOMAS_DISPONIBLES:
        return idioma_palabra
    return estado.idioma_defecto if estado else IDIOMA_DEFECTO_CANAL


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
    idioma_palabra = (detectar_idioma_palabra(palabra, estado, diccionarios)
                      if es_palabra_simple(texto) else "")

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
            idioma_palabra=idioma_palabra,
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
    if not idioma_palabra:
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
        idioma_palabra=idioma_palabra,
    )
