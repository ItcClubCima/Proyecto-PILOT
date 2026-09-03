"""
main.py

Punto de entrada del proyecto. Por ahora solo inicializa la base de
datos (crea las tablas si no existen y carga los datos de prueba de
seeds.sql la primera vez). Más adelante aquí se lanzará la interfaz
gráfica o el menú principal.
"""

from core.db import init_db
from core.config import NOMBRE_APP


def main():
    print(f"=== {NOMBRE_APP} ===")
    init_db()
    print("-> Backend listo.")


if __name__ == "__main__":
    main()