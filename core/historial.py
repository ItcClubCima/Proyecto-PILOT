"""
core/historial.py

Lógica de negocio para el historial de accesos. La usan la consola
(ui/M2-HISTORIAL_ACTIVIDAD), la GUI, y más adelante M4 (ESP32) para
registrar accesos automáticamente.
"""

from core.db import get_connection


class Gestion_Historial:
    def registrar_acceso(self, nombre):
        conn = get_connection()
        try:
            conn.execute(
                "INSERT INTO historial_accesos (nombre) VALUES (?)", (nombre,)
            )
            conn.commit()
            return True, f"Acceso registrado para '{nombre}'."
        finally:
            conn.close()

    def listar_historial(self, limite=50):
        conn = get_connection()
        try:
            return conn.execute(
                "SELECT id, nombre, hora_entrada FROM historial_accesos "
                "ORDER BY hora_entrada DESC LIMIT ?",
                (limite,),
            ).fetchall()
        finally:
            conn.close()

    def buscar_por_nombre(self, texto):
        conn = get_connection()
        try:
            return conn.execute(
                "SELECT id, nombre, hora_entrada FROM historial_accesos "
                "WHERE nombre LIKE ? ORDER BY hora_entrada DESC",
                (f"%{texto}%",),
            ).fetchall()
        finally:
            conn.close()

    def filtrar_por_fecha(self, fecha):
        conn = get_connection()
        try:
            return conn.execute(
                "SELECT id, nombre, hora_entrada FROM historial_accesos "
                "WHERE date(hora_entrada) = ? ORDER BY hora_entrada DESC",
                (fecha,),
            ).fetchall()
        finally:
            conn.close()