"""
core/config.py

Configuración centralizada del proyecto.

REGLA: ningún módulo debe tener valores "quemados" en su código
(IPs, tolerancias, rutas, nombres de archivo). Todo eso se importa
desde aquí. Si necesitas un nuevo parámetro configurable, agrégalo
en este archivo, no lo definas dentro de tu módulo.
"""

from pathlib import Path

# --- Rutas Base del Proyecto ---
# Apunta a la raíz del repositorio (sube 2 niveles desde este archivo)
BASE_DIR = Path(__file__).resolve().parent.parent

# --- Configuración de Base de Datos ---
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "sistema_acceso.db"
SCHEMA_PATH = DB_DIR / "schema.sql"
SEEDS_PATH = DB_DIR / "seeds.sql"

# --- Módulo M4: Hardware / ESP32 ---
BAUDRATE_SERIAL = 115200         # En caso de conexión vía cable USB
ESP32_TIMEOUT = 5                # Segundos de espera para peticiones HTTP

# --- Servidor Flask / Backend ---
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 5000
SECRET_KEY = "CLAVE_SEGURA_ESP32_2026"

# --- Aplicación ---
NOMBRE_APP = "Sistema de Control de Acceso - ITC"