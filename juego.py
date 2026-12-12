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

from i18n import texto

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


# Primera palabra de la cadena: palabras comunes y bonitas de 4-6
# letras por idioma (verificadas contra data/<idioma>.txt). Nada de
# nombres propios raros tipo "doris" salidos del fondo del diccionario.
PALABRAS_INICIO = {
    "es": "luna flor libro gato agua fuego noche playa viento tierra casa perro".split(),
    "en": "moon star river ocean forest apple house light dream garden".split(),
    "pl": "rzeka woda ogien ziemia wiatr kwiat morze slonce drzewo ptak ryba niebo".split(),
    "ro": "luna stea apa pamant vant floare carte mare soare padure noapte".split(),
    "fr": "lune etoile ocean foret pomme maison reve jardin fleur soleil".split(),
    "de": "mond stern fluss wasser feuer erde wind blume garten sonne nacht wald".split(),
    "pt": "agua fogo terra vento flor livro praia noite oceano jardim".split(),
    "it": "luna stella fiume acqua fuoco terra vento fiore libro notte".split(),
    "nl": "maan ster rivier water vuur aarde wind bloem tuin nacht".split(),
    "tr": "yildiz nehir ates toprak ruzgar cicek kitap deniz gunes gece orman".split(),
    "ru": "луна звезда река вода огонь земля ветер цветок книга море солнце ночь".split(),
    "uk": "місяць зірка річка вода вогонь земля вітер квітка книга море сонце".split(),
}


class Diccionario:
    """Conjunto de palabras normalizadas de un idioma."""

    def __init__(self, idioma: str, palabras):
        self.idioma = idioma
        self.palabras = {normalizar(p) for p in palabras if p.strip()}
        self._lista = sorted(self.palabras)
        # Orden de frecuencia del archivo (las listas vienen de más a
        # menos frecuente): sirve de respaldo para la primera palabra.
        self._orden = []
        vistas = set()
        for p in palabras:
            n = normalizar(p)
            if n and n not in vistas:
                vistas.add(n)
                self._orden.append(n)

    @classmethod
    def desde_archivo(cls, idioma: str, ruta: str) -> "Diccionario":
        with open(ruta, encoding="utf-8") as f:
            return cls(idioma, f.read().splitlines())

    def contiene(self, palabra_normalizada: str) -> bool:
        return palabra_normalizada in self.palabras

    def palabra_aleatoria(self, longitud_minima: int = 4) -> str:
        candidatas = [p for p in self._lista if len(p) >= longitud_minima]
        return random.choice(candidatas or self._lista)

    def palabra_inicio(self) -> str:
        """Primera palabra de una cadena nueva: común, de 4-6 letras.

        Sale de la lista curada PALABRAS_INICIO (filtrada contra este
        diccionario); si un idioma no tiene lista, de las palabras más
        frecuentes de 4-6 letras del archivo.
        """
        candidatas = [p for p in PALABRAS_INICIO.get(self.idioma, [])
                      if 4 <= len(p) <= 6 and self.contiene(p)]
        if not candidatas:
            candidatas = [p for p in self._orden[:2000]
                          if 4 <= len(p) <= 6 and p.isalpha()]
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

    @property
    def siguiente_letra(self) -> str:
        """Letra con la que debe empezar la próxima palabra (si válida)."""
        return self.palabra[-1] if self.valida and self.palabra else ""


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


async def enviar_respuesta_jugada(mensaje, contenido: str,
                                  valida: bool) -> bool:
    """Reacciona Y publica la respuesta visible de una jugada.

    Cada paso va en su propio try: si la reacción falla, el texto
    se publica igual; si responder (reply) falla —p. ej. falta el
    permiso Send Messages para el rol del bot en el canal— se
    intenta publicar como mensaje normal del canal. Nunca deja la
    jugada solo con la reacción sin avisar en los logs.
    Devuelve True si el texto quedó publicado.
    """
    try:
        await mensaje.add_reaction("✅" if valida else "❌")
    except Exception as e:  # la reacción no debe bloquear el texto
        print(f"No pude reaccionar a la jugada: {e!r}")
    try:
        await mensaje.reply(contenido, mention_author=False)
        return True
    except Exception as e:
        print(f"No pude responder a la jugada ({e!r}); "
              "intento mensaje normal en el canal")
    try:
        await mensaje.channel.send(contenido)
        return True
    except Exception as e:
        print(f"ERROR: no pude publicar la respuesta de la jugada: {e!r}. "
              "Revisa que el rol del bot tenga permiso de enviar "
              "mensajes (Send Messages) en el canal de juego.")
        return False


# ---------------- Respuestas visibles estilo Chain Bot ----------------
def formatear_respuesta_valida(idioma: str, resultado: ResultadoJugada,
                               estadisticas: EstadisticasUsuario) -> str:
    """Respuesta breve en el canal para CADA palabra válida.

    Ejemplo (es): "✅ **sol** · Cadena: 5 · Siguiente letra: **L** ·
    🔥 racha 3 · +3 pts"
    """
    respuesta = texto(
        idioma, "jugada_valida", palabra=resultado.palabra,
        longitud=resultado.longitud_cadena,
        letra=resultado.siguiente_letra.upper(),
        racha=estadisticas.racha_actual, puntos=resultado.puntos)
    if resultado.nuevo_record and resultado.longitud_cadena >= 5:
        respuesta += " " + texto(idioma, "record_corto")
    return respuesta


def formatear_respuesta_invalida(idioma: str, resultado: ResultadoJugada,
                                 estado: EstadoCanal) -> str:
    """Respuesta breve en el canal para CADA palabra inválida.

    Ejemplo (es): "❌ **perro** — La palabra debe empezar con la
    letra «a». Siguiente letra: **A**"
    """
    razon = texto(idioma, f"error_{resultado.motivo}",
                  minimo=estado.longitud_minima,
                  letra=resultado.letra_esperada)
    # Letra que toca ahora: la esperada, o la última de la cadena si
    # el error fue otro (repetida, diccionario, turno...).
    letra = resultado.letra_esperada or (estado.ultima_letra or "")
    if letra and not resultado.cadena_rota:
        return texto(idioma, "jugada_invalida", palabra=resultado.palabra,
                     razon=razon, letra=letra.upper())
    return texto(idioma, "jugada_invalida_sin_letra",
                 palabra=resultado.palabra, razon=razon)
