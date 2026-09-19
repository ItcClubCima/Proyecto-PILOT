"""
core/seguridad.py

Autenticación y administración de usuarios administradores
(tabla 'usuarios_admin'). Los passwords siempre se guardan con bcrypt,
nunca en texto plano. Solo un SUPERADMIN debería poder llamar a los
métodos de administración (crear/editar/eliminar usuarios) — esa
restricción se aplica en la capa de UI (consola o GUI), no aquí.
"""

import bcrypt
from core.db import get_connection

ROLES_VALIDOS = ["ADMIN", "SUPERADMIN"]


def _hashear(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


class Gestion_Seguridad:
    def login(self, usuario, password):
        """Devuelve un dict {usuario, rol} si las credenciales son
        correctas, o None si no lo son."""
        conn = get_connection()
        try:
            fila = conn.execute(
                "SELECT usuario, password_hash, rol FROM usuarios_admin WHERE usuario = ?",
                (usuario,),
            ).fetchone()
        finally:
            conn.close()

        if not fila:
            return None

        hash_guardado = fila["password_hash"].encode("utf-8")
        if bcrypt.checkpw(password.encode("utf-8"), hash_guardado):
            return {"usuario": fila["usuario"], "rol": fila["rol"]}
        return None

    def crear_usuario(self, usuario, password, rol):
        if rol not in ROLES_VALIDOS:
            return False, f"Rol no válido. Opciones: {', '.join(ROLES_VALIDOS)}"
        if len(password) < 6:
            return False, "La contraseña debe tener al menos 6 caracteres."

        conn = get_connection()
        try:
            existente = conn.execute(
                "SELECT id FROM usuarios_admin WHERE usuario = ?", (usuario,)
            ).fetchone()
            if existente:
                return False, f"El usuario '{usuario}' ya existe."

            conn.execute(
                "INSERT INTO usuarios_admin (usuario, password_hash, rol) VALUES (?, ?, ?)",
                (usuario, _hashear(password), rol),
            )
            conn.commit()
            return True, f"Usuario '{usuario}' creado con éxito."
        finally:
            conn.close()

    def listar_usuarios(self):
        conn = get_connection()
        try:
            return conn.execute(
                "SELECT id, usuario, rol FROM usuarios_admin ORDER BY usuario"
            ).fetchall()
        finally:
            conn.close()

    def cambiar_password(self, usuario, password_nuevo):
        if len(password_nuevo) < 6:
            return False, "La contraseña debe tener al menos 6 caracteres."
        conn = get_connection()
        try:
            fila = conn.execute(
                "SELECT id FROM usuarios_admin WHERE usuario = ?", (usuario,)
            ).fetchone()
            if not fila:
                return False, f"El usuario '{usuario}' no existe."

            conn.execute(
                "UPDATE usuarios_admin SET password_hash = ? WHERE id = ?",
                (_hashear(password_nuevo), fila["id"]),
            )
            conn.commit()
            return True, f"Contraseña de '{usuario}' actualizada."
        finally:
            conn.close()

    def cambiar_rol(self, usuario, nuevo_rol):
        if nuevo_rol not in ROLES_VALIDOS:
            return False, f"Rol no válido. Opciones: {', '.join(ROLES_VALIDOS)}"
        conn = get_connection()
        try:
            fila = conn.execute(
                "SELECT id FROM usuarios_admin WHERE usuario = ?", (usuario,)
            ).fetchone()
            if not fila:
                return False, f"El usuario '{usuario}' no existe."

            conn.execute(
                "UPDATE usuarios_admin SET rol = ? WHERE id = ?", (nuevo_rol, fila["id"])
            )
            conn.commit()
            return True, f"Rol de '{usuario}' actualizado a '{nuevo_rol}'."
        finally:
            conn.close()

    def eliminar_usuario(self, usuario, usuario_actual):
        if usuario == usuario_actual:
            return False, "No puedes eliminar tu propio usuario mientras tienes sesión iniciada."
        conn = get_connection()
        try:
            fila = conn.execute(
                "SELECT id FROM usuarios_admin WHERE usuario = ?", (usuario,)
            ).fetchone()
            if not fila:
                return False, f"El usuario '{usuario}' no existe."

            conn.execute("DELETE FROM usuarios_admin WHERE id = ?", (fila["id"],))
            conn.commit()
            return True, f"Usuario '{usuario}' eliminado."
        finally:
            conn.close()