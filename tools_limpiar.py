"""Limpia las listas FrequencyWords (hermitdave) -> data/<lang>.txt
Solo palabras de >=3 letras, solo letras del idioma, minúsculas, sin duplicados,
en orden de frecuencia. Se conservan como máximo 40000 por idioma."""
import os
import re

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
MAXIMO = 40000

for lang, patron in PATRONES.items():
    if not os.path.exists(f"data/{lang}_50k.txt"):
        continue
    vistas, limpias = set(), []
    with open(f"data/{lang}_50k.txt", encoding="utf-8") as f:
        for linea in f:
            palabra = linea.split()[0].lower() if linea.split() else ""
            if len(palabra) >= 3 and patron.match(palabra) and palabra not in vistas:
                vistas.add(palabra)
                limpias.append(palabra)
                if len(limpias) >= MAXIMO:
                    break
    with open(f"data/{lang}.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(limpias) + "\n")
    print(lang, len(limpias), "palabras")
