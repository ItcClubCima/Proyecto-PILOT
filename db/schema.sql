-- TABLA M1: Registro de Estudiantes
CREATE TABLE IF NOT EXISTS estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    num_control VARCHAR(20) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    carrera VARCHAR(100),
    estatus VARCHAR(20) DEFAULT 'ACTIVO',
    fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS credenciales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    estudiante_id INTEGER NOT NULL,
    uid_tarjeta VARCHAR(50) UNIQUE NOT NULL,
    tipo_credencial VARCHAR(30) DEFAULT 'ALUMNO',   -- Valores: ALUMNO, DOCENTE, TEMPORAL
    FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id) ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS docentes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    RFC VARCHAR(20) UNIQUE NOT NULL,  
    nombre VARCHAR(100) NOT NULL,
    departamento VARCHAR(100),                      -- Ej: Ciencias Básicas, Metal-Mecánica, Sistemas
    estatus VARCHAR(20) DEFAULT 'ACTIVO',
    fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP
);



-- TABLA M2: Historial de Entradas
CREATE TABLE IF NOT EXISTS historial_accesos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre VARCHAR(150) NOT NULL,
    hora_entrada DATETIME DEFAULT CURRENT_TIMESTAMP
);



--TABLA M3: Seguridad (Usuarios Administradores)
CREATE TABLE IF NOT EXISTS usuarios_admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) DEFAULT 'ADMIN'
);