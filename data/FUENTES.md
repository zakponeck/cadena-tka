# Fuentes de las listas de palabras

Fuente: **FrequencyWords** de hermitdave
(https://github.com/hermitdave/FrequencyWords), listas de frecuencia
de palabras generadas desde subtítulos de OpenSubtitles.
Licencia del repositorio: MIT / CC-BY-SA según el archivo; uso libre
con atribución.

## Idiomas activos: español, polaco e inglés

Archivos originales usados (contenido 2018, listas **completas**,
sin recorte por frecuencia):
`content/2018/<idioma>/<idioma>_full.txt` para es, pl y en.

Limpieza aplicada con `tools_limpiar.py`:
- Solo palabras de 3+ letras, solo letras del idioma (con sus acentos),
  minúsculas.
- **Sin filtro de contenido**: también entran las groserías que
  traiga la lista.
- Salida normalizada (sin acentos/diacríticos, ñ conservada), única
  y **ordenada**, una por línea. Así el bot la consulta en disco con
  mmap + búsqueda binaria (`DiccionarioDisco` en `juego.py`), sin
  cargar millones de palabras en RAM: arranque ~13 MB de RSS y
  ~11 µs por consulta, contra ~279 MB si se cargaran los conjuntos
  completos en memoria (medido 2026-12-12; Render free da 512 MB).

Resultado en `data/` (listas completas limpias, 29 MB en total):
- `es.txt` 922.725 palabras · 8,7 MB
- `pl.txt` 1.189.410 palabras · 11,9 MB (incluye «eukaliptus»,
  que en la fuente está en el puesto ~179.000: por eso con el
  recorte anterior de 40.000 no contaba)
- `en.txt` 1.026.173 palabras · 9,2 MB

Total: **3.138.308 palabras**.

Palabras sueltas que aun así falten (o sobren) se ajustan en vivo
con `/cadena palabra agregar|quitar` (admin); quedan guardadas en
SQLite y en el snapshot del mensaje fijado.

## Reactivar los otros 9 idiomas

El código queda preparado (patrones en `tools_limpiar.py`, textos
i18n y palabras de inicio de los 12). Para reactivar uno
(ro, fr, de, pt, it, nl, tr, ru, uk):
1. Descarga su `<idioma>_full.txt` a `data/` y corre
   `python3 tools_limpiar.py <idioma>`.
2. Añade su código a `IDIOMAS_DISPONIBLES` en `juego.py`.
3. Añade su opción a `/cadena mi-idioma` en `main.py`.

Nota: al venir de subtítulos, las listas pueden traer algún nombre
propio o forma coloquial frecuente; a cambio cubren muy bien el
vocabulario real que la gente usa jugando.
