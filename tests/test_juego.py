"""Pruebas de la lógica de Cadena TKA (sin Discord).

Correr:  python3 tests/test_juego.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from i18n import TEXTOS
from juego import (IDIOMAS_DISPONIBLES, PALABRAS_INICIO, Diccionario,
                   EstadoCanal, EstadisticasUsuario, cargar_diccionarios,
                   detectar_idioma_palabra, enviar_respuesta_jugada,
                   formatear_respuesta_invalida,
                   formatear_respuesta_valida, idioma_respuesta_para,
                   normalizar, procesar_jugada)
from persistencia import Almacen

fallos = []


def comprobar(nombre, condicion):
    print(("OK   " if condicion else "FALLO") + " " + nombre)
    if not condicion:
        fallos.append(nombre)


# --- Normalización ---
comprobar("á -> a", normalizar("Árbol") == "arbol")
comprobar("ñ se conserva", normalizar("Niño") == "niño")
comprobar("ñ distinta de n", normalizar("niño") != normalizar("nino"))
comprobar("ż -> z", normalizar("Żaba") == "zaba")
comprobar("ł -> l", normalizar("Łódź") == "lodz")
comprobar("ó polaco -> o", normalizar("Kraków") == "krakow")
comprobar("ș rumano -> s", normalizar("Școală") == "scoala")
comprobar("ê francés -> e", normalizar("Être") == "etre")
comprobar("ß alemán -> ss", normalizar("Straße") == "strasse")
comprobar("ç/ã portugués -> c/a", normalizar("Coração") == "coracao")
comprobar("à italiano -> a", normalizar("Città") == "citta")
comprobar("ş/ı turco -> s/i", normalizar("Işık") == "isik")
comprobar("ğ turco -> g", normalizar("Ağaç") == "agac")
comprobar("cirílico ё se conserva", normalizar("Ёлка") == "ёлка")
comprobar("cirílico й se conserva", normalizar("Йога") == "йога")
comprobar("cirílico ї se conserva", normalizar("Їжа") == "їжа")

# --- Diccionarios reales del repo ---
diccionarios = cargar_diccionarios(
    os.path.join(os.path.dirname(__file__), "..", "data"))
comprobar("12 idiomas cargados", set(diccionarios) == set(IDIOMAS_DISPONIBLES))
comprobar("es tiene casa", diccionarios["es"].contiene("casa"))
comprobar("en tiene house", diccionarios["en"].contiene("house"))
comprobar("pl tiene dom", diccionarios["pl"].contiene("dom"))
comprobar("inventada no está", not diccionarios["es"].contiene("xqzwkj"))

# --- Una palabra válida por idioma nuevo ---
for idioma, palabra in [("ro", "școală"), ("fr", "maison"), ("de", "haus"),
                        ("pt", "coração"), ("it", "città"), ("nl", "huis"),
                        ("tr", "ışık"), ("ru", "дом"), ("uk", "їжа")]:
    est = EstadoCanal(idiomas=[idioma])
    r = procesar_jugada(est, 1, palabra, diccionarios, EstadisticasUsuario())
    comprobar(f"{idioma}: «{palabra}» válida", r.valida)
    comprobar(f"{idioma}: idioma detectado", r.idioma_palabra == idioma)

# --- Juego básico en español ---
estado = EstadoCanal(idiomas=["es"])
ana, beto = EstadisticasUsuario(), EstadisticasUsuario()
r = procesar_jugada(estado, 1, "casa", diccionarios, ana)
comprobar("primera palabra válida", r.valida and r.longitud_cadena == 1)
r = procesar_jugada(estado, 1, "arena", diccionarios, ana)
comprobar("turno repetido rechazado", not r.valida and r.motivo == "turno_repetido")
comprobar("cadena no se rompe sin modo estricto", estado.longitud_cadena == 1)
r = procesar_jugada(estado, 2, "perro", diccionarios, beto)
comprobar("letra incorrecta rechazada",
          not r.valida and r.motivo == "letra_incorrecta" and r.letra_esperada == "a")
r = procesar_jugada(estado, 2, "arena", diccionarios, beto)
comprobar("segunda palabra válida", r.valida and estado.longitud_cadena == 2)
r = procesar_jugada(estado, 1, "arena", diccionarios, ana)
comprobar("repetida rechazada", not r.valida and r.motivo == "repetida")
r = procesar_jugada(estado, 1, "axolotlzz", diccionarios, ana)
comprobar("inventada rechazada", not r.valida and r.motivo == "no_diccionario")
r = procesar_jugada(estado, 1, "al", diccionarios, ana)
comprobar("muy corta rechazada", not r.valida and r.motivo == "muy_corta")
r = procesar_jugada(estado, 1, "dos palabras", diccionarios, ana)
comprobar("dos palabras rechazado", not r.valida and r.motivo == "no_es_palabra")

# --- Acentos y ñ en juego ---
estado2 = EstadoCanal(idiomas=["es"], cadena=["arbol"], ultimo_usuario=9)
r = procesar_jugada(estado2, 1, "limón", diccionarios, EstadisticasUsuario())
comprobar("limón tras árbol (l, acento ignorado)", r.valida)
estado3 = EstadoCanal(idiomas=["es"], cadena=["niño"], ultimo_usuario=9)
r = procesar_jugada(estado3, 1, "naranja", diccionarios, EstadisticasUsuario())
comprobar("naranja NO sigue a niño (o != n... espera o)",
          not r.valida and r.motivo == "letra_incorrecta")

# --- Polaco con diacríticos ---
estado_pl = EstadoCanal(idiomas=["pl"])
stats_pl = EstadisticasUsuario()
r = procesar_jugada(estado_pl, 1, "żaba", diccionarios, stats_pl)
comprobar("żaba válida en polaco", r.valida)
r = procesar_jugada(estado_pl, 2, "auto", diccionarios, EstadisticasUsuario())
comprobar("auto tras żaba (a)", r.valida)

# --- Un solo canal, idiomas mezclados (defecto: los 12) ---
estado_mix = EstadoCanal()
comprobar("defecto: 12 idiomas habilitados",
          estado_mix.idiomas == list(IDIOMAS_DISPONIBLES))
cadena_mix = ["haus", "școală", "auto", "ocean", "noche", "elephant",
              "tiempo"]  # de -> ro -> ... -> en/fr -> es
ok_mix = True
for i, palabra in enumerate(cadena_mix):
    r = procesar_jugada(estado_mix, 1 + i % 2, palabra, diccionarios,
                        EstadisticasUsuario())
    ok_mix = ok_mix and r.valida
comprobar("cadena mezclada de/ro/en/es válida", ok_mix)
comprobar("haus se detecta alemán",
          detectar_idioma_palabra("haus", estado_mix, diccionarios) == "de")
comprobar("tiempo se detecta español",
          detectar_idioma_palabra("tiempo", estado_mix, diccionarios) == "es")
comprobar("casa (en muchos) -> defecto del canal es",
          detectar_idioma_palabra("casa", estado_mix, diccionarios) == "es")
comprobar("inventada no se detecta",
          detectar_idioma_palabra("xqzwkj", estado_mix, diccionarios) == "")

# --- Idioma de respuesta personal ---
sin_eleccion = EstadisticasUsuario()
con_eleccion = EstadisticasUsuario(idioma_respuesta="pl")
comprobar("sin elección: idioma de la palabra",
          idioma_respuesta_para(sin_eleccion, estado_mix, "de") == "de")
comprobar("sin elección ni palabra: defecto es",
          idioma_respuesta_para(sin_eleccion, estado_mix, "") == "es")
comprobar("elección personal manda sobre la palabra",
          idioma_respuesta_para(con_eleccion, estado_mix, "de") == "pl")

# --- Textos en los 12 idiomas ---
claves = set(TEXTOS["es"])
comprobar("textos completos en 12 idiomas",
          set(TEXTOS) == set(IDIOMAS_DISPONIBLES)
          and all(set(t) == claves for t in TEXTOS.values()))
comprobar("reglas mencionan mi-idioma en los 12",
          all("/cadena mi-idioma" in t["reglas"] for t in TEXTOS.values()))

# --- Rachas y puntos ---
estado4 = EstadoCanal(idiomas=["es"])
jugador = EstadisticasUsuario()
otro = EstadisticasUsuario()
procesar_jugada(estado4, 1, "casa", diccionarios, jugador)
procesar_jugada(estado4, 2, "arena", diccionarios, otro)
procesar_jugada(estado4, 1, "avion", diccionarios, jugador)
comprobar("racha personal 2", jugador.racha_actual == 2)
comprobar("puntos casa+avion = 4+5", jugador.puntos == 9)
procesar_jugada(estado4, 2, "nube", diccionarios, otro)
r = procesar_jugada(estado4, 1, "elefante", diccionarios, jugador)
comprobar("elefante 8 letras = 13 puntos", r.valida and r.puntos == 13)
procesar_jugada(estado4, 2, "errorzz", diccionarios, otro)
procesar_jugada(estado4, 1, "zzzqq", diccionarios, jugador)
comprobar("error corta la racha", jugador.racha_actual == 0)
comprobar("mejor racha guardada", jugador.mejor_racha == 3)

# --- Modo estricto rompe la cadena ---
estado5 = EstadoCanal(idiomas=["es"], estricto=True)
procesar_jugada(estado5, 1, "casa", diccionarios, EstadisticasUsuario())
r = procesar_jugada(estado5, 2, "perro", diccionarios, EstadisticasUsuario())
comprobar("estricto: error rompe cadena",
          not r.valida and r.cadena_rota and estado5.longitud_cadena == 0)
comprobar("récord se conserva tras ruptura", estado5.record == 1)

# --- Snapshot de persistencia (mensaje fijado) ---
almacen = Almacen(":memory:")
almacen.canales[123] = EstadoCanal(idiomas=["pl"], record=17,
                                   cadena=["dom", "mama"], ultimo_usuario=7)
almacen.usuarios[7] = EstadisticasUsuario(puntos=50, mejor_racha=9,
                                          idioma_respuesta="uk")
almacen.usuarios[8] = EstadisticasUsuario(idioma_respuesta="tr")  # sin puntos
texto_fijado = almacen.texto_mensaje_fijado()
datos = Almacen.extraer_snapshot(texto_fijado)
comprobar("snapshot se extrae del mensaje", datos is not None)
almacen2 = Almacen(":memory:")
almacen2.restaurar_desde_snapshot(datos)
comprobar("canal restaurado", almacen2.canales[123].record == 17
          and almacen2.canales[123].idiomas == ["pl"])
comprobar("usuario restaurado", almacen2.usuarios[7].puntos == 50)
comprobar("idioma personal restaurado",
          almacen2.usuarios[7].idioma_respuesta == "uk")
comprobar("idioma personal sin puntos también se guarda",
          almacen2.usuarios[8].idioma_respuesta == "tr")
comprobar("mensaje ajeno no es snapshot",
          Almacen.extraer_snapshot("hola mundo") is None)

# --- Respuestas visibles estilo Chain Bot (válida e inválida) ---
estado_ux = EstadoCanal(idiomas=["es"], record=10,
                        cadena=["casa", "arena", "avion", "nube"],
                        ultimo_usuario=9)
jugador_ux = EstadisticasUsuario(racha_actual=2)
r = procesar_jugada(estado_ux, 1, "elefante", diccionarios, jugador_ux)
resp = formatear_respuesta_valida("es", r, jugador_ux)
comprobar("válida es: formato exacto",
          resp == "✅ **elefante** · Cadena: 5 · Siguiente letra: **E** "
                  "· 🔥 racha 3 · +13 pts")
estado_ux2 = EstadoCanal(idiomas=["es"], cadena=["casa"], ultimo_usuario=9)
r = procesar_jugada(estado_ux2, 1, "perro", diccionarios,
                    EstadisticasUsuario())
resp = formatear_respuesta_invalida("es", r, estado_ux2)
comprobar("inválida es: razón y letra que toca",
          resp == "❌ **perro** — La palabra debe empezar con la letra "
                  "«a». Siguiente letra: **A**")
r = procesar_jugada(estado_ux2, 1, "axolotlzz", diccionarios,
                    EstadisticasUsuario())
resp = formatear_respuesta_invalida("es", r, estado_ux2)
comprobar("inválida es (diccionario): también dice la letra",
          resp.startswith("❌ **axolotlzz** —") and resp.endswith("**A**"))
# En polaco, con la palabra y la letra en polaco
estado_ux_pl = EstadoCanal(idiomas=["pl"], cadena=["dom", "morze"],
                           ultimo_usuario=9)
jugador_pl = EstadisticasUsuario()
r = procesar_jugada(estado_ux_pl, 1, "elephantzz", diccionarios, jugador_pl)
resp_pl_inv = formatear_respuesta_invalida("pl", r, estado_ux_pl)
comprobar("inválida pl: formato polaco",
          resp_pl_inv.startswith("❌ **elephantzz** —")
          and "Następna litera: **E**" in resp_pl_inv)
r = procesar_jugada(estado_ux_pl, 1, "ekran", diccionarios, jugador_pl)
resp_pl = formatear_respuesta_valida("pl", r, jugador_pl)
comprobar("válida pl: formato polaco",
          resp_pl == "✅ **ekran** · Łańcuch: 3 · Następna litera: **N** "
                     "· 🔥 seria 1 · +5 pkt")
# Sin cadena (primera jugada fallida): sin letra que anunciar
estado_vacio = EstadoCanal(idiomas=["es"])
r = procesar_jugada(estado_vacio, 1, "zzzqq", diccionarios,
                    EstadisticasUsuario())
resp = formatear_respuesta_invalida("es", r, estado_vacio)
comprobar("inválida sin cadena: no anuncia letra",
          "Siguiente letra" not in resp)
# Récord: se anuncia en la misma respuesta
estado_rec = EstadoCanal(idiomas=["es"], record=4,
                         cadena=["casa", "arena", "avion", "nube"],
                         ultimo_usuario=9)
jugador_rec = EstadisticasUsuario()
r = procesar_jugada(estado_rec, 1, "elefante", diccionarios, jugador_rec)
comprobar("récord en la respuesta válida",
          formatear_respuesta_valida("es", r, jugador_rec)
          .endswith("🏆 ¡Nuevo récord del canal!"))
# Las claves nuevas existen en los 12 idiomas (ya cubierto arriba por
# igualdad de claves) y el inicio trae palabra, letra e idiomas
comprobar("inicio menciona mi-idioma en los 12",
          all("/cadena mi-idioma" in t["cadena_iniciada"]
              and "{palabra}" in t["cadena_iniciada"]
              and "{letra}" in t["cadena_iniciada"]
              and "{idiomas}" in t["cadena_iniciada"]
              for t in TEXTOS.values()))

# --- Primera palabra común de 4-6 letras (nada de "doris") ---
for idioma in IDIOMAS_DISPONIBLES:
    dicc = diccionarios[idioma]
    candidatas = [p for p in PALABRAS_INICIO[idioma]
                  if 4 <= len(p) <= 6 and dicc.contiene(p)]
    comprobar(f"{idioma}: lista de inicio válida en diccionario",
              len(candidatas) >= 8)
    muestras = {dicc.palabra_inicio() for _ in range(60)}
    comprobar(f"{idioma}: primera palabra común 4-6 letras",
              muestras <= set(candidatas))

# --- Bug 1: la jugada válida publica el texto, no solo la reacción ---
import asyncio


class _CanalFalso:
    def __init__(self, falla=False):
        self.enviados = []
        self.falla = falla

    async def send(self, contenido):
        if self.falla:
            raise RuntimeError("403 Missing Permissions")
        self.enviados.append(contenido)


class _MensajeFalso:
    def __init__(self, falla_reaccion=False, falla_reply=False,
                 falla_canal=False):
        self.reacciones = []
        self.respuestas = []
        self.channel = _CanalFalso(falla=falla_canal)
        self.falla_reaccion = falla_reaccion
        self.falla_reply = falla_reply

    async def add_reaction(self, emoji):
        if self.falla_reaccion:
            raise RuntimeError("403 Missing Permissions")
        self.reacciones.append(emoji)

    async def reply(self, contenido, mention_author=False):
        if self.falla_reply:
            raise RuntimeError("403 Missing Permissions")
        self.respuestas.append(contenido)


# Caso real reportado: cadena ["tierra"], jugada "amigo"
estado_bug = EstadoCanal(cadena=["tierra"], ultimo_usuario=9)
jugador_bug = EstadisticasUsuario()
r = procesar_jugada(estado_bug, 1, "amigo", diccionarios, jugador_bug)
texto_bug = formatear_respuesta_valida("es", r, jugador_bug)
msg = _MensajeFalso()
publicado = asyncio.run(enviar_respuesta_jugada(msg, texto_bug, True))
comprobar("bug1: válida publica texto además de ✅",
          publicado and msg.reacciones == ["✅"]
          and msg.respuestas == ["✅ **amigo** · Cadena: 2 · "
                                 "Siguiente letra: **O** · 🔥 racha 1 "
                                 "· +5 pts"])
msg = _MensajeFalso(falla_reply=True)
publicado = asyncio.run(enviar_respuesta_jugada(msg, texto_bug, True))
comprobar("bug1: si reply falla, publica mensaje normal en el canal",
          publicado and msg.channel.enviados == [texto_bug])
msg = _MensajeFalso(falla_reaccion=True)
publicado = asyncio.run(enviar_respuesta_jugada(msg, texto_bug, True))
comprobar("bug1: si la reacción falla, el texto se publica igual",
          publicado and msg.respuestas == [texto_bug])
msg = _MensajeFalso(falla_reply=True, falla_canal=True)
publicado = asyncio.run(enviar_respuesta_jugada(msg, texto_bug, False))
comprobar("bug1: sin permiso de enviar, devuelve False y reacciona ❌",
          not publicado and msg.reacciones == ["❌"])

# --- Bug 2: restauración de config+cadena desde snapshot simulado ---
import tempfile


class _AutorFalso:
    def __init__(self, id):
        self.id = id


class _MensajeSnapshot:
    def __init__(self, autor_id, content):
        self.author = _AutorFalso(autor_id)
        self.content = content


# Almacén "antes del reinicio": canal activo con cadena en curso
antes = Almacen(os.path.join(tempfile.mkdtemp(), "antes.sqlite"))
canal_id = 1502136635700019471
estado_antes = EstadoCanal(idiomas=["es", "en", "pl"], estricto=True,
                           cadena=["tierra", "amigo"], ultimo_usuario=111,
                           record=7)
antes.canales[canal_id] = estado_antes
antes.guardar_canal(canal_id)
stats_antes = antes.obtener_usuario(111)
stats_antes.puntos, stats_antes.racha_actual = 42, 3
stats_antes.idioma_respuesta = "pl"
antes.guardar_usuario(111)
texto_snapshot = antes.texto_mensaje_fijado()

# El snapshot quedó SIN fijar (pin sin permiso) entre mensajes ajenos,
# incluido uno ajeno con el marcador: solo vale el del propio bot.
bot_id = 1581287920277659748
mensajes_canal = [
    _MensajeSnapshot(999, "CADENA_TKA_STATS_V1\n```json\n"
                          "{\"canales\":{}}\n```"),
    _MensajeSnapshot(bot_id, "mensaje normal del bot"),
    _MensajeSnapshot(bot_id, texto_snapshot),
]
encontrado, datos = Almacen.buscar_snapshot(mensajes_canal, bot_id)
comprobar("bug2: encuentra el snapshot propio aunque no esté fijado",
          encontrado is mensajes_canal[2] and datos is not None)
comprobar("bug2: sin snapshot propio devuelve None",
          Almacen.buscar_snapshot(mensajes_canal[:2], bot_id)
          == (None, None))

# Almacén "después del reinicio" (SQLite vacío, como en Render)
despues = Almacen(os.path.join(tempfile.mkdtemp(), "despues.sqlite"))
comprobar("bug2: tras reinicio el canal no existe antes de restaurar",
          despues.obtener_canal(canal_id) is None)
despues.restaurar_desde_snapshot(datos)
restaurado = despues.obtener_canal(canal_id)
comprobar("bug2: config del canal restaurada (idiomas y estricto)",
          restaurado is not None
          and restaurado.idiomas == ["es", "en", "pl"]
          and restaurado.estricto is True)
comprobar("bug2: cadena en curso restaurada",
          restaurado.cadena == ["tierra", "amigo"]
          and restaurado.ultimo_usuario == 111
          and restaurado.record == 7)
comprobar("bug2: estadísticas e idioma personal restaurados",
          despues.usuarios[111].puntos == 42
          and despues.usuarios[111].racha_actual == 3
          and despues.usuarios[111].idioma_respuesta == "pl")
# Y la cadena restaurada sigue jugable sin /cadena iniciar
r = procesar_jugada(restaurado, 222, "oso", diccionarios,
                    EstadisticasUsuario())
comprobar("bug2: se puede seguir jugando tras restaurar", r.valida)


print()
if fallos:
    print(f"{len(fallos)} FALLOS: {fallos}")
    sys.exit(1)
print("Todas las pruebas pasaron ✔")
