import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

import bcrypt
from core.db import get_connection


class Gestion_Seguridad:
    """Autenticación de usuarios administradores (tabla 'usuarios_admin').
    Los passwords se guardan con bcrypt, nunca en texto plano."""

    def login(self, usuario, password):
        """Devuelve un dict con {usuario, rol} si las credenciales son
        correctas, o None si no lo son. No revela si falló el usuario
        o el password, por seguridad."""
        conn = get_connection()
        try:
            fila = conn.execute(
                "SELECT usuario, password_hash, rol FROM usuarios_admin WHERE usuario = ?",
                (usuario,),
            ).fetchone()
        finally:
            conn.close()

        if not fila:
            print("\n[!] Usuario o contraseña incorrectos.")
            return None

        hash_guardado = fila["password_hash"].encode("utf-8")
        password_bytes = password.encode("utf-8")

        if bcrypt.checkpw(password_bytes, hash_guardado):
            print(f"\n[✓] Acceso concedido. Bienvenido, '{usuario}' (rol: {fila['rol']}).")
            return {"usuario": fila["usuario"], "rol": fila["rol"]}
        else:
            print("\n[!] Usuario o contraseña incorrectos.")
            return None


if __name__ == "__main__":
    gestor = Gestion_Seguridad()
    print(" LOGIN - MÓDULO DE SEGURIDAD ")
    usuario = input("Usuario: ").strip()
    password = input("Contraseña: ").strip()
    resultado = gestor.login(usuario, password)
    if resultado:
        print(f"Sesión iniciada como {resultado['rol']}.")