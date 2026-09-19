import sqlite3
from core.config import DB_PATH, SCHEMA_PATH, SEEDS_PATH

# Tablas que seeds.sql llena. Si CUALQUIERA de ellas ya tiene datos,
# no se vuelve a correr seeds.sql completo (evita choques de UNIQUE
# si alguna quedó vacía pero otras no).
_TABLAS_CON_SEEDS = [
    "estudiantes", "docentes", "historial_accesos",
    "usuarios_admin", "credenciales",
]


def get_connection() -> sqlite3.Connection:
    """Devuelve una conexión lista para usar, con foreign keys activadas
    y filas accesibles por nombre de columna (row['nombre'])."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def _necesita_seeds(conn: sqlite3.Connection) -> bool:
    """Solo carga seeds.sql si TODAS las tablas relevantes están vacías.
    Si alguna ya tiene datos (aunque otra esté vacía), se omite la carga
    para no intentar volver a insertar filas que ya existen."""
    for tabla in _TABLAS_CON_SEEDS:
        try:
            cur = conn.execute(f"SELECT COUNT(*) FROM {tabla}")
            if cur.fetchone()[0] > 0:
                return False
        except sqlite3.OperationalError:
            # La tabla todavía no existe (primera vez): sí hace falta sembrar.
            return True
    return True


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

    # 2. Cargar datos de prueba (solo si ninguna tabla relevante tiene datos)
    if load_seeds and SEEDS_PATH.exists() and _necesita_seeds(conn):
        with open(SEEDS_PATH, "r", encoding="utf-8") as f:
            try:
                conn.executescript(f.read())
                print("-> Datos de prueba cargados desde seeds.sql.")
            except sqlite3.IntegrityError as e:
                # Red de seguridad: si aun así hay choque de datos,
                # se avisa en vez de tumbar la aplicación.
                print(f"-> Aviso: no se cargaron los datos de prueba ({e}).")
                conn.rollback()

    conn.commit()
    conn.close()