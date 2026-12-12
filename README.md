# 🔗 Cadena TKA

Bot de cadena de palabras para el servidor TKA, mejor que el Word Chain
actual:

- **Un solo canal, español, polaco e inglés mezclados** en la
  misma cadena. Una palabra vale si está en cualquiera de los
  diccionarios habilitados (un admin puede deshabilitar los que
  no quiera). El código queda preparado para reactivar más
  idiomas (ver `data/FUENTES.md`).
- **Idioma de respuesta personal**: cada jugador elige con
  `/cadena mi-idioma` en qué idioma le responde el bot; si no
  elige, responde en el idioma de su palabra.
- **Diccionarios completos en disco** (3,1 millones de palabras
  entre los tres idiomas, sin filtro de contenido): las palabras
  inventadas no cuentan. Se consultan con mmap + búsqueda binaria,
  sin cargarlas en RAM (~13 MB de RSS al arrancar; Render free da
  512 MB). Un admin puede agregar/quitar palabras sueltas con
  `/cadena palabra`.
- **Responde a cada jugada**, estilo Word Chain Bot: ✅ y mensaje
  breve con la cadena, la siguiente letra, tu racha y tus puntos
  si la palabra vale; ❌ con la razón y la letra que toca si no.
  Nunca se queda callado ante una palabra en el canal de juego.
- **Rachas personales** de aciertos, **puntos** por palabra y
  **récords** de cadena por canal y del servidor.
- **Modo estricto** opcional por canal: un error rompe la cadena.
  Sin modo estricto, el error se marca con ❌ y la cadena sigue.
- Los acentos no importan (á = a, ż = z, ł = l), pero la **ñ**
  es distinta de la n.
- Las estadísticas sobreviven a los reinicios de Render free:
  se sincronizan a un mensaje fijado (ver abajo).

## Reglas

1. Escribe una palabra que empiece con la **última letra** de la anterior.
2. Sin repetir palabras en la misma cadena.
3. No puedes jugar dos veces seguidas.
4. Mínimo 3 letras y debe existir en el diccionario.
5. Puntos: 1 por letra, +5 si la palabra tiene 8 o más letras.
6. Un error corta tu racha personal.

## Comandos

| Comando | Qué hace | Quién |
|---|---|---|
| `/cadena iniciar [idiomas]` | Activa el juego en el canal y pone la primera palabra. Sin argumento: español, polaco e inglés. Opcional: lista separada por coma (`es,pl`) | Admin |
| `/cadena idioma <idiomas>` | Deja habilitados solo esos idiomas en el canal y reinicia la cadena | Admin |
| `/cadena mi-idioma <idioma>` | Elige tu idioma de respuesta personal (o `auto`: el idioma de tu palabra) | Todos |
| `/cadena modo <estricto>` | `true`: un error rompe la cadena. `false`: solo se marca | Admin |
| `/cadena reiniciar` | Reinicia la cadena del canal | Admin |
| `/cadena palabra agregar\|quitar <palabra> <idioma>` | Agrega o quita una palabra del diccionario (es/pl/en/todos); queda guardada tras reinicios | Admin |
| `/cadena reglas` | Muestra las reglas | Todos |
| `/cadena racha [jugador]` | Racha, puntos, aciertos y errores | Todos |
| `/cadena top` | Tabla de líderes y récords | Todos |

Los mensajes para cada jugador salen en su idioma personal
(`/cadena mi-idioma`); si no eligió, en el idioma del diccionario
donde encajó su palabra, y si encaja en varios, en español.
Hay textos completos (errores, reglas, racha, top) en español,
polaco e inglés (y preparados los de otros 9 idiomas).

## Crear la app de Discord

1. Entra a https://discord.com/developers/applications con la cuenta
   del bot y pulsa **New Application**. Nombre: `Cadena TKA`.
2. En **Bot** → **Add Bot**. Copia el **token** (va en la variable
   `DISCORD_TOKEN`, nunca en el código).
3. En **Bot** → **Privileged Gateway Intents**, activa
   **Message Content Intent** (sin esto el bot no puede leer las
   palabras que escribe la gente).
4. En **OAuth2 → URL Generator**: marca el scope `bot` y
   `applications.commands`, y los permisos: Ver canal, Enviar
   mensajes, Añadir reacciones, Gestionar mensajes (para fijar el
   mensaje de estadísticas) y Leer historial.
5. Abre la URL generada e invita el bot al servidor TKA.

## Variables de entorno

| Variable | Obligatoria | Para qué |
|---|---|---|
| `DISCORD_TOKEN` | Sí | Token del bot |
| `PORT` | La pone Render | Puerto del servidor web (defecto 10000) |
| `STATS_CHANNEL_ID` | No, recomendada | ID de un canal (puede ser privado) donde el bot fija el mensaje con las estadísticas. Sin ella, todo vive en SQLite y se pierde en cada reinicio de Render |

Para obtener el ID del canal: Ajustes de Discord → Avanzado → Modo
desarrollador, luego clic derecho en el canal → Copiar ID del canal.

## Despliegue en Render (free)

1. Sube este repo a GitHub.
2. En Render (cuenta del bot): **New → Web Service**, conecta el repo.
   - Runtime: Python 3
   - Build command: `pip install -r requirements.txt`
   - Start command: `python main.py`
   - Plan: Free
3. En **Environment**, agrega `DISCORD_TOKEN` y `STATS_CHANNEL_ID`.
4. Crea un monitor en UptimeRobot (cada 5 minutos) apuntando a la URL
   del servicio, igual que con los otros bots, para que no se duerma.

> Render free borra el disco en cada reinicio/despliegue. Por eso las
> estadísticas y la configuración de canales se guardan también en el
> mensaje fijado de `STATS_CHANNEL_ID` y se restauran al arrancar.
> Ojo: en el mensaje fijado caben los 100 usuarios con más puntos.

## Reactivar otro idioma

Ver `data/FUENTES.md`: genera su lista completa ordenada con
`tools_limpiar.py`, añade el código a `IDIOMAS_DISPONIBLES` en
`juego.py` y su opción a `/cadena mi-idioma` en `main.py`.

## Pruebas

```bash
python3 tests/test_juego.py
```

Prueba la lógica completa sin Discord: normalización, diccionarios
completos en disco (incluido «eukaliptus» en polaco), validación,
cadena mezclada es/pl/en, detección de idioma de la palabra,
idioma de respuesta personal, turnos, repeticiones, rachas,
puntos, modo estricto, palabras agregadas/quitadas y el snapshot
de persistencia.

## Estructura

- `main.py` — bot de Discord, comandos, servidor web para Render
- `juego.py` — lógica pura del juego (sin Discord)
- `i18n.py` — textos en es/pl/en (preparados otros 9)
- `persistencia.py` — SQLite + sincronización al mensaje fijado
- `data/` — listas de palabras (ver `data/FUENTES.md`)
- `tests/test_juego.py` — pruebas
