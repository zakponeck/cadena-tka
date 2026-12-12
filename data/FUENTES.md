# Fuentes de las listas de palabras

Fuente: **FrequencyWords** de hermitdave
(https://github.com/hermitdave/FrequencyWords), listas de frecuencia
de palabras generadas desde subtítulos de OpenSubtitles.
Licencia del repositorio: MIT / CC-BY-SA según el archivo; uso libre
con atribución.

Archivos originales usados (contenido 2018, top 50.000 por idioma):
- `content/2018/es/es_50k.txt`
- `content/2018/en/en_50k.txt`
- `content/2018/pl/pl_50k.txt`

Limpieza aplicada con `tools_limpiar.py`:
- Solo palabras de 3+ letras, solo letras del idioma (con sus acentos),
  minúsculas, sin duplicados, en orden de frecuencia.
- Máximo 40.000 palabras por idioma (las más frecuentes).

Resultado en `data/`:
- `es.txt` — 40.000 palabras (~350 KB)
- `en.txt` — 40.000 palabras (~320 KB)
- `pl.txt` — 40.000 palabras (~365 KB)

Nota: al venir de subtítulos, las listas pueden traer algún nombre
propio o forma coloquial frecuente; a cambio cubren muy bien el
vocabulario real que la gente usa jugando.
