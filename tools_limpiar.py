"""Genera data/<idioma>.txt desde las listas COMPLETAS de
FrequencyWords (hermitdave).

Uso: descarga content/2018/<idioma>/<idioma>_full.txt de
https://github.com/hermitdave/FrequencyWords a data/ y corre
este script. Limpieza: solo palabras de >=3 letras, solo letras
del idioma, minúsculas, SIN filtro de contenido (las groserías
que traiga la lista también entran). La salida va normalizada
(sin acentos/diacríticos, ñ conservada), única y ORDENADA, una
por línea: así el bot la consulta en disco con mmap + búsqueda
binaria sin cargarla en RAM (ver DiccionarioDisco en juego.py).

Idiomas activos: es, pl, en. Los patrones de los otros 9 quedan
para reactivarlos: genera su archivo y añádelo a
IDIOMAS_DISPONIBLES en juego.py y a /cadena mi-idioma en main.py.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from juego import normalizar

PATRONES = {
    "es": re.compile(r"^[a-záéíóúüñ]+$"),
    "en": re.compile(r"^[a-z]+$"),
    "pl": re.compile(r"^[a-ząćęłńóśźż]+$"),
    "ro": re.compile(r"^[a-zăâîșşțţ]+$"),
    "fr": re.compile(r"^[a-zàâäçéèêëîïôöùûüÿæœ]+$"),
    "de": re.compile(r"^[a-zäöüß]+$"),
    "pt": re.compile(r"^[a-záàâãçéêíóôõúü]+$"),
    "it": re.compile(r"^[a-zàèéìíîòóùú]+$"),
    "nl": re.compile(r"^[a-zäëïöüáéíóúè]+$"),
    "tr": re.compile(r"^[a-zçğışöü]+$"),
    "ru": re.compile(r"^[а-яё]+$"),
    "uk": re.compile(r"^[а-щьюяєіїґ]+$"),
}
ACTIVOS = ("es", "pl", "en")

if __name__ == "__main__":
    idiomas = sys.argv[1:] or list(ACTIVOS)
    for lang in idiomas:
        patron = PATRONES[lang]
        origen = f"data/{lang}_full.txt"
        if not os.path.exists(origen):
            print(lang, "sin", origen, "- se salta")
            continue
        limpias = set()
        with open(origen, encoding="utf-8") as f:
            for linea in f:
                partes = linea.split()
                palabra = partes[0].lower() if partes else ""
                if len(palabra) >= 3 and patron.match(palabra):
                    limpias.add(normalizar(palabra))
        with open(f"data/{lang}.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(sorted(limpias)) + "\n")
        print(lang, len(limpias), "palabras")
