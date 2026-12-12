"""Cadena TKA — bot de cadena de palabras para el servidor TKA.

Mejoras frente al Word Chain actual:
- Español, inglés y polaco activos a la vez, cada canal con su(s)
  idioma(s) configurable(s) por un admin.
- Validación contra diccionario real (data/es.txt, en.txt, pl.txt).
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
from juego import IDIOMAS_DISPONIBLES, EstadoCanal, cargar_diccionarios, procesar_jugada
from persistencia import Almacen

CARPETA = os.path.dirname(os.path.abspath(__file__))
DICCIONARIOS = cargar_diccionarios(os.path.join(CARPETA, "data"))
ALMACEN = Almacen(os.path.join(CARPETA, "cadena_tka.sqlite"))
STATS_CHANNEL_ID = int(os.environ.get("STATS_CHANNEL_ID") or 0)

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)
arbol = app_commands.CommandTree(bot)
grupo = app_commands.Group(name="cadena", description="Juego de cadena de palabras de TKA")
arbol.add_command(grupo)


def es_admin(interaccion: discord.Interaction) -> bool:
    return (interaccion.user.guild_permissions.administrator
            if interaccion.guild else False)


def idioma_canal(estado: EstadoCanal) -> str:
    return estado.idiomas[0] if estado.idiomas else "es"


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
async def restaurar_desde_fijado():
    if not STATS_CHANNEL_ID:
        return
    canal = bot.get_channel(STATS_CHANNEL_ID)
    if canal is None:
        print("STATS_CHANNEL_ID no accesible; sigo solo con SQLite")
        return
    try:
        fijados = await canal.pins()
    except discord.HTTPException as e:
        print(f"No pude leer los fijados: {e}")
        return
    for mensaje in fijados:
        if mensaje.author == bot.user:
            datos = Almacen.extraer_snapshot(mensaje.content)
            if datos:
                ALMACEN.restaurar_desde_snapshot(datos)
                print(f"Estadísticas restauradas del mensaje fijado "
                      f"({len(ALMACEN.canales)} canales, "
                      f"{len(ALMACEN.usuarios)} usuarios)")
                return
    print("Sin mensaje fijado de estadísticas todavía; empiezo con SQLite")


@tasks.loop(seconds=15)
async def sincronizar_fijado():
    if not STATS_CHANNEL_ID or not ALMACEN.toca_sincronizar():
        return
    canal = bot.get_channel(STATS_CHANNEL_ID)
    if canal is None:
        return
    contenido = ALMACEN.texto_mensaje_fijado()
    if len(contenido) > 2000:
        print("Snapshot demasiado grande para un mensaje; no sincronizo")
        ALMACEN.marcar_sincronizado()
        return
    try:
        fijados = await canal.pins()
        propio = next((m for m in fijados if m.author == bot.user
                       and Almacen.extraer_snapshot(m.content) is not None), None)
        if propio:
            await propio.edit(content=contenido)
        else:
            mensaje = await canal.send(contenido)
            await mensaje.pin()
        ALMACEN.marcar_sincronizado()
    except discord.HTTPException as e:
        print(f"Error sincronizando estadísticas: {e}")


# ---------------- Juego en mensajes ----------------
@bot.event
async def on_ready():
    await arbol.sync()
    await restaurar_desde_fijado()
    if not sincronizar_fijado.is_running():
        sincronizar_fijado.start()
    print(f"Cadena TKA conectado como {bot.user} "
          f"(diccionarios: {', '.join(f'{i}={len(d)}' for i, d in DICCIONARIOS.items())})")


@bot.event
async def on_message(mensaje: discord.Message):
    if mensaje.author.bot or not mensaje.guild:
        return
    estado = ALMACEN.obtener_canal(mensaje.channel.id)
    if estado is None:
        return  # canal sin juego configurado
    contenido = mensaje.content.strip()
    if not contenido or " " in contenido:
        return  # conversación normal, no es una jugada
    stats = ALMACEN.obtener_usuario(mensaje.author.id)
    resultado = procesar_jugada(estado, mensaje.author.id, contenido,
                                DICCIONARIOS, stats)
    ALMACEN.guardar_canal(mensaje.channel.id)
    ALMACEN.guardar_usuario(mensaje.author.id)
    idioma = idioma_canal(estado)
    if resultado.valida:
        await mensaje.add_reaction("✅")
        if resultado.nuevo_record and resultado.longitud_cadena >= 5:
            await mensaje.channel.send(texto(
                idioma, "nuevo_record", longitud=resultado.longitud_cadena))
        elif resultado.longitud_cadena % 10 == 0:
            await mensaje.channel.send(texto(
                idioma, "hito_cadena", longitud=resultado.longitud_cadena,
                letra=estado.ultima_letra))
    else:
        await mensaje.add_reaction("❌")
        aviso = texto(idioma, f"error_{resultado.motivo}",
                      minimo=estado.longitud_minima,
                      letra=resultado.letra_esperada)
        await mensaje.channel.send(f"{mensaje.author.mention} {aviso}",
                                   delete_after=10)
        if resultado.cadena_rota:
            await mensaje.channel.send(texto(idioma, "cadena_rota"))


# ---------------- Comandos /cadena ----------------
@grupo.command(name="iniciar", description="Activa el juego en este canal y pone la primera palabra")
@app_commands.describe(idiomas="Idioma(s) del canal: es, en, pl (separados por coma). Defecto: es")
async def iniciar(interaccion: discord.Interaction, idiomas: str = "es"):
    if not es_admin(interaccion):
        await interaccion.response.send_message(
            "Solo un administrador puede iniciar el juego en un canal.",
            ephemeral=True)
        return
    elegidos = [i.strip().lower() for i in idiomas.split(",") if i.strip()]
    invalidos = [i for i in elegidos if i not in DICCIONARIOS]
    if not elegidos or invalidos:
        await interaccion.response.send_message(
            f"Idiomas válidos: {', '.join(DICCIONARIOS)}. "
            f"Recibí: {idiomas}", ephemeral=True)
        return
    estado = ALMACEN.obtener_canal(interaccion.channel.id) or EstadoCanal()
    estado.idiomas = elegidos
    estado.reiniciar_cadena()
    primera = DICCIONARIOS[elegidos[0]].palabra_aleatoria()
    estado.cadena = [primera]
    ALMACEN.canales[interaccion.channel.id] = estado
    ALMACEN.guardar_canal(interaccion.channel.id)
    await interaccion.response.send_message(texto(
        elegidos[0], "cadena_iniciada", palabra=primera, letra=primera[-1]))


@grupo.command(name="idioma", description="Cambia el/los idioma(s) de juego de este canal (admin)")
@app_commands.describe(idiomas="es, en, pl o varios separados por coma, p. ej. es,pl")
async def idioma(interaccion: discord.Interaction, idiomas: str):
    if not es_admin(interaccion):
        await interaccion.response.send_message(
            "Solo un administrador puede cambiar el idioma del canal.",
            ephemeral=True)
        return
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    if estado is None:
        await interaccion.response.send_message(
            "Este canal no tiene el juego activo. Usa /cadena iniciar.",
            ephemeral=True)
        return
    elegidos = [i.strip().lower() for i in idiomas.split(",") if i.strip()]
    if not elegidos or any(i not in DICCIONARIOS for i in elegidos):
        await interaccion.response.send_message(
            f"Idiomas válidos: {', '.join(DICCIONARIOS)}.", ephemeral=True)
        return
    estado.idiomas = elegidos
    estado.reiniciar_cadena()
    ALMACEN.guardar_canal(interaccion.channel.id)
    nombres = ", ".join(NOMBRES_IDIOMA[i] for i in elegidos)
    await interaccion.response.send_message(
        f"Idioma(s) del canal: **{nombres}**. Cadena reiniciada; "
        "cualquiera puede poner la primera palabra.")


@grupo.command(name="modo", description="Activa o desactiva el modo estricto en este canal (admin)")
@app_commands.describe(estricto="true: un error rompe la cadena; false: el error solo se marca")
async def modo(interaccion: discord.Interaction, estricto: bool):
    if not es_admin(interaccion):
        await interaccion.response.send_message(
            "Solo un administrador puede cambiar el modo.", ephemeral=True)
        return
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    if estado is None:
        await interaccion.response.send_message(
            "Este canal no tiene el juego activo. Usa /cadena iniciar.",
            ephemeral=True)
        return
    estado.estricto = estricto
    ALMACEN.guardar_canal(interaccion.channel.id)
    await interaccion.response.send_message(
        "Modo estricto **activado**: un error rompe la cadena. 💥"
        if estricto else
        "Modo estricto **desactivado**: el error se marca y la cadena sigue.")


@grupo.command(name="reiniciar", description="Reinicia la cadena de este canal (admin)")
async def reiniciar(interaccion: discord.Interaction):
    if not es_admin(interaccion):
        await interaccion.response.send_message(
            "Solo un administrador puede reiniciar la cadena.", ephemeral=True)
        return
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    if estado is None:
        await interaccion.response.send_message(
            "Este canal no tiene el juego activo. Usa /cadena iniciar.",
            ephemeral=True)
        return
    estado.reiniciar_cadena()
    ALMACEN.guardar_canal(interaccion.channel.id)
    await interaccion.response.send_message(
        texto(idioma_canal(estado), "cadena_reiniciada"))


@grupo.command(name="reglas", description="Muestra las reglas del juego")
async def reglas(interaccion: discord.Interaction):
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    idiomas = (", ".join(NOMBRES_IDIOMA[i] for i in estado.idiomas)
               if estado else "sin activar en este canal")
    minimo = estado.longitud_minima if estado else 3
    estricto = "sí 💥" if estado and estado.estricto else "no"
    embed = discord.Embed(title="🔗 Cadena TKA — Reglas", color=0x7FD4FF)
    embed.description = (
        f"• Escribe una palabra que empiece con la **última letra** de la anterior.\n"
        f"• Sin repetir palabras en la misma cadena.\n"
        f"• No puedes jugar dos veces seguidas.\n"
        f"• Mínimo **{minimo} letras** y debe existir en el diccionario "
        f"(palabras inventadas no cuentan).\n"
        f"• Los acentos no importan (á = a, ż = z, ł = l), pero la **ñ** "
        f"es distinta de la n.\n"
        f"• Puntos: 1 por letra, +5 si la palabra tiene 8+ letras.\n"
        f"• Un error corta tu racha personal.\n\n"
        f"**Este canal:** idiomas {idiomas} · modo estricto: {estricto}\n"
        f"Comandos: /cadena racha · /cadena top"
    )
    await interaccion.response.send_message(embed=embed)


@grupo.command(name="racha", description="Muestra tu racha y tus puntos (o los de otro jugador)")
@app_commands.describe(jugador="Jugador a consultar (opcional)")
async def racha(interaccion: discord.Interaction,
                jugador: discord.Member = None):
    objetivo = jugador or interaccion.user
    stats = ALMACEN.obtener_usuario(objetivo.id)
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    lineas = [
        f"**{objetivo.display_name}**",
        f"🔥 Racha actual: **{stats.racha_actual}** aciertos seguidos",
        f"⭐ Mejor racha: **{stats.mejor_racha}**",
        f"🏅 Puntos: **{stats.puntos}**",
        f"✅ Aciertos: {stats.aciertos} · ❌ Errores: {stats.errores}",
    ]
    if estado:
        lineas.append(
            f"🔗 Cadena actual del canal: **{estado.longitud_cadena}** "
            f"(récord: {estado.record})")
    await interaccion.response.send_message("\n".join(lineas))


@grupo.command(name="top", description="Tabla de líderes y récords de cadena")
async def top(interaccion: discord.Interaction):
    embed = discord.Embed(title="🏆 Cadena TKA — Líderes", color=0xFFD700)
    medallas = ["🥇", "🥈", "🥉"]
    lineas = []
    for posicion, (user_id, stats) in enumerate(ALMACEN.top_usuarios(10), 1):
        marca = medallas[posicion - 1] if posicion <= 3 else f"{posicion}."
        lineas.append(f"{marca} <@{user_id}> — **{stats.puntos}** puntos "
                      f"(mejor racha {stats.mejor_racha})")
    embed.description = "\n".join(lineas) or "Todavía no hay puntos. ¡A jugar!"
    estado = ALMACEN.obtener_canal(interaccion.channel.id)
    if estado:
        embed.add_field(name="Récord de este canal",
                        value=f"{estado.record} palabras", inline=True)
    embed.add_field(name="Récord del servidor",
                    value=f"{ALMACEN.record_servidor()} palabras", inline=True)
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
