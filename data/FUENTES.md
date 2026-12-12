# Fuentes de las listas de palabras

Fuente: **FrequencyWords** de hermitdave
(https://github.com/hermitdave/FrequencyWords), listas de frecuencia
de palabras generadas desde subtítulos de OpenSubtitles.
Licencia del repositorio: MIT / CC-BY-SA según el archivo; uso libre
con atribución.

Archivos originales usados (contenido 2018, top 50.000 por idioma):
`content/2018/<idioma>/<idioma>_50k.txt` para los 12 idiomas:
es, en, pl, ro, fr, de, pt, it, nl, tr, ru, uk.

Limpieza aplicada con `tools_limpiar.py`:
- Solo palabras de 3+ letras, solo letras del idioma (con sus acentos),
  minúsculas, sin duplicados, en orden de frecuencia.
- Máximo 40.000 palabras por idioma (las más frecuentes).

Resultado en `data/` (40.000 palabras cada una):
- `es.txt` ~341 KB · `en.txt` ~312 KB · `pl.txt` ~356 KB
- `ro.txt` ~338 KB · `fr.txt` ~338 KB · `de.txt` ~361 KB
- `pt.txt` ~337 KB · `it.txt` ~342 KB · `nl.txt` ~345 KB
- `tr.txt` ~380 KB · `ru.txt` ~620 KB · `uk.txt` ~596 KB

Nota: al venir de subtítulos, las listas pueden traer algún nombre
propio o forma coloquial frecuente; a cambio cubren muy bien el
vocabulario real que la gente usa jugando.
