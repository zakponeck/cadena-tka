"""Pruebas de la lógica de Cadena TKA (sin Discord).

Correr:  python3 tests/test_juego.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from juego import (Diccionario, EstadoCanal, EstadisticasUsuario,
                   cargar_diccionarios, normalizar, procesar_jugada)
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

# --- Diccionarios reales del repo ---
diccionarios = cargar_diccionarios(
    os.path.join(os.path.dirname(__file__), "..", "data"))
comprobar("3 idiomas cargados", set(diccionarios) == {"es", "en", "pl"})
comprobar("es tiene casa", diccionarios["es"].contiene("casa"))
comprobar("en tiene house", diccionarios["en"].contiene("house"))
comprobar("pl tiene dom", diccionarios["pl"].contiene("dom"))
comprobar("inventada no está", not diccionarios["es"].contiene("xqzwkj"))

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

# --- Varios idiomas a la vez en un canal ---
estado_mix = EstadoCanal(idiomas=["es", "en", "pl"])
r = procesar_jugada(estado_mix, 1, "house", diccionarios, EstadisticasUsuario())
comprobar("inglés válido en canal mixto", r.valida)
r = procesar_jugada(estado_mix, 2, "elefante", diccionarios, EstadisticasUsuario())
comprobar("español tras inglés (e)", r.valida)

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
almacen.usuarios[7] = EstadisticasUsuario(puntos=50, mejor_racha=9)
texto_fijado = almacen.texto_mensaje_fijado()
datos = Almacen.extraer_snapshot(texto_fijado)
comprobar("snapshot se extrae del mensaje", datos is not None)
almacen2 = Almacen(":memory:")
almacen2.restaurar_desde_snapshot(datos)
comprobar("canal restaurado", almacen2.canales[123].record == 17
          and almacen2.canales[123].idiomas == ["pl"])
comprobar("usuario restaurado", almacen2.usuarios[7].puntos == 50)
comprobar("mensaje ajeno no es snapshot",
          Almacen.extraer_snapshot("hola mundo") is None)

print()
if fallos:
    print(f"{len(fallos)} FALLOS: {fallos}")
    sys.exit(1)
print("Todas las pruebas pasaron ✔")
