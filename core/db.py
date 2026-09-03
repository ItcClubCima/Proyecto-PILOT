import sqlite3
from core.config import DB_PATH, SCHEMA_PATH, SEEDS_PATH


def get_connection() -> sqlite3.Connection:
    """Devuelve una conexión lista para usar, con foreign keys activadas
    y filas accesibles por nombre de columna (row['nombre'])."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def _db_esta_vacia(conn: sqlite3.Connection) -> bool:
    """Revisa si ya hay estudiantes registrados, para no volver a insertar
    los datos de seeds.sql cada vez que arranca la aplicación."""
    cur = conn.execute("SELECT COUNT(*) FROM estudiantes")
    return cur.fetchone()[0] == 0


def init_db(load_seeds: bool = True) -> None:
    """Crea las tablas del proyecto si no existen ejecutando schema.sql y
    opcionalmente carga los datos iniciales de prueba (seeds.sql).
    Se llama una sola vez, al arrancar la aplicación (ver main.py)."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection()

    # Optimización de concurrencia para lecturas y escrituras locales
    conn.execute("PRAGMA journal_mode = WAL")

    # 1. Crear la estructura de tablas
    if SCHEMA_PATH.exists():
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        print("-> Tablas inicializadas correctamente desde schema.sql.")

    # 2. Cargar datos de prueba (solo si la BD está vacía)
    if load_seeds and SEEDS_PATH.exists() and _db_esta_vacia(conn):
        with open(SEEDS_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        print("-> Datos de prueba cargados desde seeds.sql.")

    conn.commit()
    conn.close()