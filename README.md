# 🔗 Cadena TKA

Bot de cadena de palabras para el servidor TKA, mejor que el Word Chain
actual:

- **Español, inglés y polaco activos a la vez**, cada canal con su(s)
  idioma(s) configurable(s). El bot actual solo permite 2 idiomas.
- **Diccionario real** (40.000 palabras frecuentes por idioma):
  las palabras inventadas no cuentan.
- **Rachas personales** de aciertos, **puntos** por palabra y
  **récords** de cadena por canal y del servidor.
- **Modo estricto** opcional por canal: un error rompe la cadena.
  Sin modo estricto, el error se marca con ❌ y la cadena sigue.
- Los acentos no importan (á = a, ż = z, ł = l), pero la **ñ** es
  distinta de la n.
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
| `/cadena iniciar [idiomas]` | Activa el juego en el canal y pone la primera palabra. Idiomas: `es`, `en`, `pl` o varios separados por coma (`es,pl`) | Admin |
| `/cadena idioma <idiomas>` | Cambia el/los idioma(s) del canal y reinicia la cadena | Admin |
| `/cadena modo <estricto>` | `true`: un error rompe la cadena. `false`: solo se marca | Admin |
| `/cadena reiniciar` | Reinicia la cadena del canal | Admin |
| `/cadena reglas` | Muestra las reglas | Todos |
| `/cadena racha [jugador]` | Racha, puntos, aciertos y errores | Todos |
| `/cadena top` | Tabla de líderes y récords | Todos |

Los mensajes del juego salen en el primer idioma configurado en el
canal (español, inglés o polaco).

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

## Agregar un idioma nuevo

1. Deja su lista en `data/<codigo>.txt` (una palabra por línea).
2. Añade el código a `IDIOMAS_DISPONIBLES` en `juego.py`.
3. Añade sus textos en `i18n.py` (opcional; si falta, usa español).

## Pruebas

```bash
python3 tests/test_juego.py
```

Prueba la lógica completa sin Discord: normalización (es/pl),
validación, turnos, repeticiones, rachas, puntos, modo estricto
y el snapshot de persistencia.

## Estructura

- `main.py` — bot de Discord, comandos, servidor web para Render
- `juego.py` — lógica pura del juego (sin Discord)
- `i18n.py` — textos en español, inglés y polaco
- `persistencia.py` — SQLite + sincronización al mensaje fijado
- `data/` — listas de palabras (ver `data/FUENTES.md`)
- `tests/test_juego.py` — pruebas
