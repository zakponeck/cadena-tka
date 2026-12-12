"""Cadena TKA — bot de cadena de palabras para el servidor TKA.

Mejoras frente al Word Chain actual:
- UN solo canal de juego con español, polaco e inglés mezclados
  en la misma cadena (un admin puede deshabilitar los que no
  quiera; el código queda preparado para reactivar más idiomas).
- Cada jugador elige su idioma de respuesta con /cadena mi-idioma;
  si no eligió, el bot responde en el idioma de su palabra.
- Validación contra diccionario real (data/<idioma>.txt).
- Rachas personales, puntos por palabra y récords por canal y servidor.
- Modo estricto opcional por canal (el error rompe la cadena).
- Estadísticas sincronizadas a un mensaje fijado para sobrevivir
  a los reinicios de Render free (ver persistencia.py).

Variables de entorno:
- DISCORD_TOKEN (obligatoria)
- PORT (la pone Render; defecto 10000)
- STATS_CHANNEL_ID (opcional; canal donde fijar las estadísticas)
"""
import asyncio
import os

import discord
from aiohttp import web
from discord import app_commands
from discord.ext import tasks

from i18n import NOMBRES_IDIOMA, texto
from juego import (IDIOMAS_DEFECTO, DiccionarioConExtras, EstadoCanal,
                   cargar_diccionarios, enviar_respuesta_jugada,
                   es_palabra_simple, formatear_respuesta_invalida,
                   formatear_respuesta_valida, idioma_respuesta_para,
                   normalizar, procesar_jugada)
from persistencia import Almacen

CARPETA = os.path.dirname(os.path.abspath(__file__))
ALMACEN = Almacen(os.path.join(CARPETA, "cadena_tka.sqlite"))
# Diccionarios completos en disco (mmap, sin cargar en RAM) con la
# capa de palabras agregadas/quitadas por admin (/cadena palabra).
DICCIONARIOS = {
    idioma: DiccionarioConExtras(
        dicc, ALMACEN.palabras_agregadas[idioma],
        ALMACEN.palabras_quitadas[idioma])
    for idioma, dicc in cargar_diccionarios(
        os.path.join(CARPETA, "data")).items()}
STATS_CHANNEL_ID = int(os.environ.get("STATS_CHANNEL_ID") or 0)

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)
arbol = app_commands.CommandTree(bot)
grupo = app_commands.Group(name="cadena", description="Juego de cadena de palabras de TKA")
arbol.add_command(grupo)

# Se activa cuando el arranque terminó de restaurar el snapshot.
# Jugadas y comandos esperan a esto: si no, un /cadena reiniciar
# justo tras un despliegue veía el almacén vacío y decía que el
# canal no tenía el juego activo.
RESTAURADO = asyncio.Event()


async def esperar_restauracion():
    if not RESTAURADO.is_set():
        try:
            await asyncio.wait_for(RESTAURADO.wait(), timeout=30)
        except asyncio.TimeoutError:
            print("La restauración tardó demasiado; sigo con lo que haya")


def es_admin(interaccion: discord.Interaction) -> bool:
    return (interaccion.user.guild_permissions.administrator
            if interaccion.guild else False)


def idioma_para(usuario_id: int, estado: EstadoCanal = None,
                idioma_palabra: str = "") -> str:
    """Idioma de respuesta para un jugador (personal > palabra > canal)."""
    stats = ALMACEN.obtener_usuario(usuario_id)
    return idioma_respuesta_para(stats, estado, idioma_palabra)


# ---------------- Servidor web para Render/UptimeRobot ----------------
async def _raiz(_peticion):
    return web.Response(text="Cadena TKA OK")


async def iniciar_web():
    app = web.Application()
    app.router.add_get("/", _raiz)
    runner = web.AppRunner(app)
    await runner.setup()
    puerto = int(os.environ.get("PORT", "10000"))
    await web.TCPSite(runner, "0.0.0.0", puerto).start()
    print(f"Servidor web escuchando en el puerto {puerto}")


# ---------------- Sincronización a mensaje fijado ----------------
async def _canal_stats():
    if not STATS_CHANNEL_ID:
        return None
    canal = bot.get_channel(STATS_CHANNEL_ID)
    if canal is None:
        try:
            canal = await bot.fetch_channel(STATS_CHANNEL_ID)
        except discord.HTTPException as e:
            print(f"STATS_CHANNEL_ID no accesible ({e}); sigo solo con SQLite")
    return canal


async def _buscar_mensaje_snapshot(canal):
    """Mensaje-snapshot propio, fijado o no.

    Antes solo se miraban los fijados: si fijar fallaba por falta
    de permiso Manage Messages en el canal de estadísticas, el
    snapshot nunca se restauraba tras un reinicio y cada reintento
    de sincronización dejaba otro mensaje suelto. Ahora también se
    busca en el historial reciente del canal.
    """
    candidatos = []
    try:
        candidatos.extend(await canal.pins())
    except discord.HTTPException as e:
        print(f"No pude leer los fijados: {e}")
    mensaje, datos = Almacen.buscar_snapshot(candidatos, bot.user.id)
    if mensaje is not None:
        return mensaje, datos
    try:
        historial = [m async for m in canal.history(limit=50)]
    except discord.HTTPException as e:
        print(f"No pude leer el historial de estadísticas: {e}")
        return None, None
    return Almacen.buscar_snapshot(historial, bot.user.id)


async def restaurar_desde_fijado():
    canal = await _canal_stats()
    if canal is None:
        return
    _mensaje, datos = await _buscar_mensaje_snapshot(canal)
    if datos:
        ALMACEN.restaurar_desde_snapshot(datos)
        print(f"Estadísticas restauradas del snapshot "
              f"({len(ALMACEN.canales)} canales, "
              f"{len(ALMACEN.usuarios)} usuarios)")
    else:
        print("Sin snapshot de estadísticas todavía; empiezo con SQLite")


@tasks.loop(seconds=5)
async def sincronizar_fijado():
    if not STATS_CHANNEL_ID or not ALMACEN.toca_sincronizar():
        return
    canal = await _canal_stats()
    if canal is None:
        return
    contenido = ALMACEN.texto_mensaje_fijado()
    if len(contenido) > 2000:
        print("Snapshot demasiado grande para un mensaje; no sincronizo")
        ALMACEN.marcar_sincronizado()
        return
    try:
        propio, _datos = await _buscar_mensaje_snapshot(canal)
        if propio:
            await propio.edit(content=contenido)
        else:
            propio = await canal.send(contenido)
        # Fijar es opcional: sin permiso Manage Messages el snapshot
        # queda como mensaje normal y se encuentra por historial.
        # Que fijar falle NO debe impedir marcar la sincronización.
        try:
            await propio.pin()
        except discord.HTTPException as e:
            print(f"No pude fijar el snapshot ({e}); queda sin fijar, "
                  "se restaurará desde el historial del canal")
        ALMACEN.marcar_sincronizado()
    except discord.HTTPException as e:
        print(f"Error sincronizando estadísticas: {e}")


# ---------------- Juego en mensajes ----------------
@bot.event
async def on_ready():
    # Restaurar ANTES que nada: sincronizar comandos puede tardar y
    # mientras tanto una jugada o un /cadena reiniciar verían el
    # almacén vacío ("este canal no tiene el juego activo").
    if not RESTAURADO.is_set():  # on_ready puede repetirse al reconectar
        try:
            await restaurar_desde_fijado()
        except Exception as e:
            print(f"Error restaurando el snapshot: {e!r}")
        finally:
            RESTAURADO.set()
    if not sincronizar_fijado.is_running():
        sincronizar_fijado.start()
    await arbol.sync()
    print(f"Cadena TKA conectado como {bot.user} "
          f"(diccionarios en disco: {', '.join(DICCIONARIOS)})")


@bot.event
async def on_message(mensaje: discord.Message):
    # Ignora en silencio: otros bots, DMs, canales sin juego,
    # conversación (varias palabras) y comandos de otros bots.
    if mensaje.author.bot or not mensaje.guild:
        return
    await esperar_restauracion()
    estado = ALMACEN.obtener_canal(mensaje.channel.id)
    if estado is None:
        return  # canal sin juego configurado
    contenido = mensaje.content.strip().strip("¡!¿?.,;:\"'()")
    if not es_palabra_simple(contenido):
        return  # no es un intento de jugada de una sola palabra
    # Toda jugada de una palabra recibe reacción Y respuesta visible,
    # estilo Word Chain Bot: nunca se queda callado.
    stats = ALMACEN.obtener_usuario(mensaje.author.id)
    resultado = procesar_jugada(estado, mensaje.author.id, contenido,
                                DICCIONARIOS, stats)
    ALMACEN.guardar_canal(mensaje.channel.id)
    ALMACEN.guardar_usuario(mensaje.author.id)
    idioma = idioma_para(mensaje.author.id, estado, resultado.idioma_palabra)
    # Reacción Y texto visible siempre; cada paso con su propio
    # try y respaldo (reply -> mensaje normal) para que la jugada
    # nunca quede solo con la reacción.
    if resultado.valida:
        await enviar_respuesta_jugada(
            mensaje, formatear_respuesta_valida(idioma, resultado, stats),
            valida=True)
    else:
        await enviar_respuesta_jugada(
            mensaje, formatear_respuesta_invalida(idioma, resultado, estado),
            valida=False)
        if resultado.cadena_rota:
            try:
                await mensaje.channel.send(texto(idioma, "cadena_rota"))
            except discord.HTTPException as e:
                print(f"No pude avisar la cadena rota: {e}")


# ---------------- Comandos /cadena ----------------
def _arrancar_cadena(estado: EstadoCanal) -> str:
    """Reinicia la cadena con una primera palabra común y la devuelve."""
    estado.reiniciar_cadena()
    primera = DICCIONARIOS[estado.idioma_defecto].palabra_inicio()
    estado.cadena = [primera]
    return primera


def _embed_inicio(idioma: str, estado: EstadoCanal, primera: str):
    """Mensaje de inicio estilo Chain Bot: título, palabra, letra..."""
    nombres = ", ".join(NOMBRES_IDIOMA[i] for i in estado.idiomas)
    return discord.Embed(
        description=texto(idioma, "cadena_iniciada", palabra=primera,
                          letra=primera[-1].upper(), idiomas=nombres),
        color=0x7FD4FF)


def _parsear_idiomas(idiomas: str):
    elegidos = [i.strip().lower() for i in idiomas.split(",") if i.strip()]
    if not elegidos or any(i not in DICCIONARIOS for i in elegidos):
        return None
    return elegidos


async def _solo_admin(interaccion: discord.Interaction) -> bool:
    """True si es admin; si no, responde en su idioma y devuelve False."""
    if es_admin(interaccion):
        return True
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    await interaccion.response.send_message(
        texto(idioma_para(interaccion.user.id, estado), "solo_admin"),
        ephemeral=True)
    return False


async def _estado_o_aviso(interaccion: discord.Interaction):
    await esperar_restauracion()
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    if estado is None:
        await interaccion.response.send_message(
            texto(idioma_para(interaccion.user.id), "canal_sin_juego"),
            ephemeral=True)
    return estado


@grupo.command(name="iniciar", description="Activa el juego en este canal y pone la primera palabra")
@app_commands.describe(idiomas="Idiomas habilitados separados por coma (es,pl,en). Defecto: los tres")
async def iniciar(interaccion: discord.Interaction, idiomas: str = ""):
    await esperar_restauracion()
    if not await _solo_admin(interaccion):
        return
    elegidos = (_parsear_idiomas(idiomas) if idiomas
                else [i for i in IDIOMAS_DEFECTO if i in DICCIONARIOS])
    if not elegidos:
        await interaccion.response.send_message(
            texto(idioma_para(interaccion.user.id), "idiomas_validos",
                  idiomas=", ".join(DICCIONARIOS)), ephemeral=True)
        return
    estado = ALMACEN.obtener_canal(interaccion.channel.id) or EstadoCanal()
    estado.idiomas = elegidos
    primera = _arrancar_cadena(estado)
    ALMACEN.canales[interaccion.channel.id] = estado
    ALMACEN.guardar_canal(interaccion.channel.id)
    await interaccion.response.send_message(embed=_embed_inicio(
        idioma_para(interaccion.user.id, estado), estado, primera))


@grupo.command(name="idioma", description="Habilita/deshabilita idiomas de juego en este canal (admin)")
@app_commands.describe(idiomas="Idiomas que quedan habilitados, separados por coma, p. ej. es,en,pl,ro")
async def idioma(interaccion: discord.Interaction, idiomas: str):
    if not await _solo_admin(interaccion):
        return
    estado = await _estado_o_aviso(interaccion)
    if estado is None:
        return
    elegidos = _parsear_idiomas(idiomas)
    if not elegidos:
        await interaccion.response.send_message(
            texto(idioma_para(interaccion.user.id, estado), "idiomas_validos",
                  idiomas=", ".join(DICCIONARIOS)), ephemeral=True)
        return
    estado.idiomas = elegidos
    primera = _arrancar_cadena(estado)
    ALMACEN.guardar_canal(interaccion.channel.id)
    await interaccion.response.send_message(embed=_embed_inicio(
        idioma_para(interaccion.user.id, estado), estado, primera))


@grupo.command(name="mi-idioma", description="Elige el idioma en que el bot te responde a ti")
@app_commands.describe(idioma="Tu idioma de respuesta, o auto para que responda en el idioma de tu palabra")
@app_commands.choices(idioma=[
    app_commands.Choice(name="Español", value="es"),
    app_commands.Choice(name="English", value="en"),
    app_commands.Choice(name="Polski", value="pl"),
    app_commands.Choice(name="Automático / Auto", value="auto"),
])
async def mi_idioma(interaccion: discord.Interaction,
                    idioma: app_commands.Choice[str]):
    await esperar_restauracion()
    stats = ALMACEN.obtener_usuario(interaccion.user.id)
    stats.idioma_respuesta = "" if idioma.value == "auto" else idioma.value
    ALMACEN.guardar_usuario(interaccion.user.id)
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    if idioma.value == "auto":
        respuesta = texto(idioma_para(interaccion.user.id, estado),
                          "mi_idioma_auto")
    else:
        respuesta = texto(idioma.value, "mi_idioma_confirmacion")
    await interaccion.response.send_message(respuesta, ephemeral=True)


@grupo.command(name="modo", description="Activa o desactiva el modo estricto en este canal (admin)")
@app_commands.describe(estricto="true: un error rompe la cadena; false: el error solo se marca")
async def modo(interaccion: discord.Interaction, estricto: bool):
    if not await _solo_admin(interaccion):
        return
    estado = await _estado_o_aviso(interaccion)
    if estado is None:
        return
    estado.estricto = estricto
    ALMACEN.guardar_canal(interaccion.channel.id)
    await interaccion.response.send_message(texto(
        idioma_para(interaccion.user.id, estado),
        "modo_estricto_on" if estricto else "modo_estricto_off"))


@grupo.command(name="reiniciar", description="Reinicia la cadena de este canal (admin)")
async def reiniciar(interaccion: discord.Interaction):
    if not await _solo_admin(interaccion):
        return
    estado = await _estado_o_aviso(interaccion)
    if estado is None:
        return
    primera = _arrancar_cadena(estado)
    ALMACEN.guardar_canal(interaccion.channel.id)
    await interaccion.response.send_message(embed=_embed_inicio(
        idioma_para(interaccion.user.id, estado), estado, primera))


@grupo.command(name="palabra", description="Agrega o quita una palabra del diccionario (admin)")
@app_commands.describe(
    accion="agregar: la palabra contará como válida; quitar: dejará de contar",
    palabra="La palabra, una sola y solo letras",
    idioma="Idioma al que aplica, o todos")
@app_commands.choices(
    accion=[app_commands.Choice(name="agregar", value="agregar"),
            app_commands.Choice(name="quitar", value="quitar")],
    idioma=[app_commands.Choice(name="Español", value="es"),
            app_commands.Choice(name="Polski", value="pl"),
            app_commands.Choice(name="English", value="en"),
            app_commands.Choice(name="Todos", value="todos")])
async def palabra(interaccion: discord.Interaction,
                  accion: app_commands.Choice[str], palabra: str,
                  idioma: app_commands.Choice[str]):
    await esperar_restauracion()
    if not await _solo_admin(interaccion):
        return
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    idioma_resp = idioma_para(interaccion.user.id, estado)
    limpia = palabra.strip().strip("¡!¿?.,;:\"'()")
    if not es_palabra_simple(limpia):
        await interaccion.response.send_message(
            texto(idioma_resp, "palabra_invalida"), ephemeral=True)
        return
    normalizada = normalizar(limpia)
    idiomas = (list(DICCIONARIOS) if idioma.value == "todos"
               else [idioma.value])
    cambio = False
    for i in idiomas:
        if accion.value == "agregar":
            cambio = ALMACEN.agregar_palabra(i, normalizada) or cambio
        else:
            cambio = ALMACEN.quitar_palabra(i, normalizada) or cambio
    clave = ("palabra_agregada" if accion.value == "agregar"
             else "palabra_quitada") if cambio else "palabra_sin_cambio"
    await interaccion.response.send_message(
        texto(idioma_resp, clave, palabra=normalizada,
              idiomas=", ".join(idiomas)), ephemeral=True)


@grupo.command(name="reglas", description="Muestra las reglas del juego")
async def reglas(interaccion: discord.Interaction):
    await esperar_restauracion()
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    idioma = idioma_para(interaccion.user.id, estado)
    idiomas = (", ".join(NOMBRES_IDIOMA[i] for i in estado.idiomas)
               if estado else texto(idioma, "sin_activar"))
    minimo = estado.longitud_minima if estado else 3
    estricto = "sí 💥" if estado and estado.estricto else "no"
    embed = discord.Embed(title=texto(idioma, "reglas_titulo"),
                          color=0x7FD4FF)
    embed.description = texto(idioma, "reglas", minimo=minimo,
                              idiomas=idiomas, estricto=estricto)
    await interaccion.response.send_message(embed=embed)


@grupo.command(name="racha", description="Muestra tu racha y tus puntos (o los de otro jugador)")
@app_commands.describe(jugador="Jugador a consultar (opcional)")
async def racha(interaccion: discord.Interaction,
                jugador: discord.Member = None):
    await esperar_restauracion()
    objetivo = jugador or interaccion.user
    stats = ALMACEN.obtener_usuario(objetivo.id)
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    idioma = idioma_para(interaccion.user.id, estado)
    lineas = [
        f"**{objetivo.display_name}**",
        texto(idioma, "racha_actual", valor=stats.racha_actual),
        texto(idioma, "mejor_racha", valor=stats.mejor_racha),
        texto(idioma, "puntos", valor=stats.puntos),
        texto(idioma, "aciertos_errores",
              aciertos=stats.aciertos, errores=stats.errores),
    ]
    if estado:
        lineas.append(texto(idioma, "cadena_canal",
                            longitud=estado.longitud_cadena,
                            record=estado.record))
    await interaccion.response.send_message("\n".join(lineas))


@grupo.command(name="top", description="Tabla de líderes y récords de cadena")
async def top(interaccion: discord.Interaction):
    await esperar_restauracion()
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    idioma = idioma_para(interaccion.user.id, estado)
    embed = discord.Embed(title=texto(idioma, "top_titulo"), color=0xFFD700)
    medallas = ["🥇", "🥈", "🥉"]
    lineas = []
    for posicion, (user_id, stats) in enumerate(ALMACEN.top_usuarios(10), 1):
        marca = medallas[posicion - 1] if posicion <= 3 else f"{posicion}."
        lineas.append(texto(idioma, "top_linea", marca=marca, user_id=user_id,
                            puntos=stats.puntos,
                            mejor_racha=stats.mejor_racha))
    embed.description = "\n".join(lineas) or texto(idioma, "top_vacio")
    if estado:
        embed.add_field(name=texto(idioma, "record_canal"),
                        value=texto(idioma, "palabras", valor=estado.record),
                        inline=True)
    embed.add_field(name=texto(idioma, "record_servidor"),
                    value=texto(idioma, "palabras",
                                valor=ALMACEN.record_servidor()),
                    inline=True)
    await interaccion.response.send_message(embed=embed)


async def main():
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Falta la variable de entorno DISCORD_TOKEN")
    await iniciar_web()
    async with bot:
        await bot.start(token)


if __name__ == "__main__":
    asyncio.run(main())
