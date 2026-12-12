"""Persistencia de Cadena TKA.

Render free borra el disco en cada reinicio, así que además de
SQLite el estado se sincroniza a un mensaje fijado (pinned) en el
canal indicado por STATS_CHANNEL_ID: el bot lo lee al arrancar
y lo actualiza tras los cambios (con una espera mínima entre
escrituras para no saturar Discord).

El mensaje fijado lleva el marcador CADENA_TKA_STATS_V1 y un JSON
con la configuración de canales y las estadísticas. Como un
mensaje de Discord admite 2000 caracteres, se guardan como
máximo los 100 usuarios con más puntos.
"""
import json
import sqlite3
import time

from juego import IDIOMAS_DISPONIBLES, EstadoCanal, EstadisticasUsuario

MARCADOR = "CADENA_TKA_STATS_V1"
MAX_USUARIOS_SNAPSHOT = 100
ESPERA_ENTRE_SINCRONIZACIONES = 10  # segundos


class Almacen:
    def __init__(self, ruta_db: str = "cadena_tka.sqlite"):
        self.conexion = sqlite3.connect(ruta_db)
        self.conexion.execute(
            "CREATE TABLE IF NOT EXISTS canales "
            "(channel_id INTEGER PRIMARY KEY, datos TEXT)")
        self.conexion.execute(
            "CREATE TABLE IF NOT EXISTS usuarios "
            "(user_id INTEGER PRIMARY KEY, datos TEXT)")
        self.conexion.execute(
            "CREATE TABLE IF NOT EXISTS extras "
            "(id INTEGER PRIMARY KEY, datos TEXT)")
        self.conexion.commit()
        self.canales = {}    # channel_id -> EstadoCanal
        self.usuarios = {}   # user_id -> EstadisticasUsuario
        # Palabras agregadas/quitadas por admin (/cadena palabra),
        # por idioma, normalizadas. Se persisten aquí y en el snapshot.
        self.palabras_agregadas = {i: set() for i in IDIOMAS_DISPONIBLES}
        self.palabras_quitadas = {i: set() for i in IDIOMAS_DISPONIBLES}
        self._ultima_sincronizacion = 0.0
        self._sincronizacion_pendiente = False
        self._cargar_sqlite()

    # ---------- SQLite ----------
    def _cargar_sqlite(self):
        for channel_id, datos in self.conexion.execute(
                "SELECT channel_id, datos FROM canales"):
            self.canales[channel_id] = EstadoCanal.desde_dict(json.loads(datos))
        for user_id, datos in self.conexion.execute(
                "SELECT user_id, datos FROM usuarios"):
            self.usuarios[user_id] = EstadisticasUsuario.desde_dict(json.loads(datos))
        fila = self.conexion.execute(
            "SELECT datos FROM extras WHERE id = 1").fetchone()
        if fila:
            self._cargar_extras(json.loads(fila[0]))

    def _cargar_extras(self, datos: dict):
        for idioma in IDIOMAS_DISPONIBLES:
            self.palabras_agregadas[idioma] = set(
                datos.get("agregadas", {}).get(idioma, []))
            self.palabras_quitadas[idioma] = set(
                datos.get("quitadas", {}).get(idioma, []))

    def _extras_a_dict(self) -> dict:
        return {
            "agregadas": {i: sorted(s) for i, s in
                          self.palabras_agregadas.items() if s},
            "quitadas": {i: sorted(s) for i, s in
                         self.palabras_quitadas.items() if s},
        }

    def guardar_extras(self):
        self.conexion.execute(
            "INSERT OR REPLACE INTO extras VALUES (1, ?)",
            (json.dumps(self._extras_a_dict()),))
        self.conexion.commit()
        self._sincronizacion_pendiente = True

    def agregar_palabra(self, idioma: str, palabra_normalizada: str) -> bool:
        """True si cambió algo (no estaba ya agregada)."""
        cambio = (palabra_normalizada
                  not in self.palabras_agregadas[idioma])
        self.palabras_agregadas[idioma].add(palabra_normalizada)
        self.palabras_quitadas[idioma].discard(palabra_normalizada)
        self.guardar_extras()
        return cambio

    def quitar_palabra(self, idioma: str, palabra_normalizada: str) -> bool:
        """True si cambió algo (no estaba ya quitada)."""
        cambio = (palabra_normalizada
                  not in self.palabras_quitadas[idioma])
        self.palabras_quitadas[idioma].add(palabra_normalizada)
        self.palabras_agregadas[idioma].discard(palabra_normalizada)
        self.guardar_extras()
        return cambio

    def guardar_canal(self, channel_id: int):
        estado = self.canales[channel_id]
        self.conexion.execute(
            "INSERT OR REPLACE INTO canales VALUES (?, ?)",
            (channel_id, json.dumps(estado.a_dict())))
        self.conexion.commit()
        self._sincronizacion_pendiente = True

    def guardar_usuario(self, user_id: int):
        stats = self.usuarios[user_id]
        self.conexion.execute(
            "INSERT OR REPLACE INTO usuarios VALUES (?, ?)",
            (user_id, json.dumps(stats.a_dict())))
        self.conexion.commit()
        self._sincronizacion_pendiente = True

    def obtener_canal(self, channel_id: int):
        return self.canales.get(channel_id)

    def obtener_usuario(self, user_id: int) -> EstadisticasUsuario:
        if user_id not in self.usuarios:
            self.usuarios[user_id] = EstadisticasUsuario()
        return self.usuarios[user_id]

    def record_servidor(self) -> int:
        return max((c.record for c in self.canales.values()), default=0)

    def top_usuarios(self, limite: int = 10):
        ordenados = sorted(self.usuarios.items(),
                           key=lambda par: par[1].puntos, reverse=True)
        return ordenados[:limite]

    # ---------- Snapshot para el mensaje fijado ----------
    def snapshot_json(self) -> str:
        top = self.top_usuarios(MAX_USUARIOS_SNAPSHOT)
        datos = {
            "canales": {str(cid): estado.a_dict()
                        for cid, estado in self.canales.items()},
            "usuarios": {str(uid): stats.a_dict() for uid, stats in top},
            # Preferencias de idioma de TODOS los que eligieron, en
            # forma compacta, aunque no estén en el top de puntos.
            "idiomas_usuarios": {
                str(uid): stats.idioma_respuesta
                for uid, stats in self.usuarios.items()
                if stats.idioma_respuesta},
            # Palabras agregadas/quitadas por admin (/cadena palabra)
            "extras": self._extras_a_dict(),
        }
        return json.dumps(datos, ensure_ascii=False, separators=(",", ":"))

    def texto_mensaje_fijado(self) -> str:
        return (f"{MARCADOR}\n"
                "```json\n"
                f"{self.snapshot_json()}\n"
                "```")

    def restaurar_desde_snapshot(self, datos: dict):
        """Reemplaza el estado en memoria y en SQLite con el snapshot."""
        self.canales = {int(cid): EstadoCanal.desde_dict(d)
                        for cid, d in datos.get("canales", {}).items()}
        self.usuarios = {int(uid): EstadisticasUsuario.desde_dict(d)
                         for uid, d in datos.get("usuarios", {}).items()}
        for uid, idioma in datos.get("idiomas_usuarios", {}).items():
            self.obtener_usuario(int(uid)).idioma_respuesta = (
                idioma if idioma in IDIOMAS_DISPONIBLES else "")
        self._cargar_extras(datos.get("extras", {}))
        self.conexion.execute("DELETE FROM canales")
        self.conexion.execute("DELETE FROM usuarios")
        for cid, estado in self.canales.items():
            self.conexion.execute("INSERT INTO canales VALUES (?, ?)",
                                  (cid, json.dumps(estado.a_dict())))
        for uid, stats in self.usuarios.items():
            self.conexion.execute("INSERT INTO usuarios VALUES (?, ?)",
                                  (uid, json.dumps(stats.a_dict())))
        self.conexion.execute(
            "INSERT OR REPLACE INTO extras VALUES (1, ?)",
            (json.dumps(self._extras_a_dict()),))
        self.conexion.commit()

    @staticmethod
    def buscar_snapshot(mensajes, autor_id: int):
        """Busca el mensaje-snapshot propio entre mensajes del canal.

        No exige que esté fijado: si el bot no tiene permiso de
        fijar (Manage Messages) en el canal de estadísticas, el
        snapshot queda como mensaje normal y aun así debe poder
        restaurarse y editarse. Devuelve (mensaje, datos) o
        (None, None).
        """
        for mensaje in mensajes:
            autor = getattr(mensaje, "author", None)
            if getattr(autor, "id", None) != autor_id:
                continue
            datos = Almacen.extraer_snapshot(
                getattr(mensaje, "content", "") or "")
            if datos is not None:
                return mensaje, datos
        return None, None

    @staticmethod
    def extraer_snapshot(texto_mensaje: str):
        """Devuelve el dict del snapshot si el mensaje es nuestro."""
        if not texto_mensaje or MARCADOR not in texto_mensaje:
            return None
        inicio = texto_mensaje.find("{")
        fin = texto_mensaje.rfind("}")
        if inicio == -1 or fin == -1 or fin <= inicio:
            return None
        try:
            return json.loads(texto_mensaje[inicio:fin + 1])
        except json.JSONDecodeError:
            return None

    def toca_sincronizar(self) -> bool:
        if not self._sincronizacion_pendiente:
            return False
        return (time.time() - self._ultima_sincronizacion
                >= ESPERA_ENTRE_SINCRONIZACIONES)

    def marcar_sincronizado(self):
        self._ultima_sincronizacion = time.time()
        self._sincronizacion_pendiente = False
