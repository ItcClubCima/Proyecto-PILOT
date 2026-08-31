# Proyecto PILOT — Sistema de Control de Acceso (Cerradura)

Sistema de control de acceso mediante credenciales RFID para estudiantes y docentes, con registro de historial de entradas.

## Estado del proyecto



## Estructura

- `core/` — Lógica compartida (config, conexión a base de datos, tema de UI)
- `db/` — Estructura de tablas (`schema.sql`) y datos de prueba (`seeds.sql`)
- `ui/` — Un módulo por función:
  - `M1-REGISTRO_ESTUDIANTES/m1-registroestudiantes.py` — Alta de estudiantes, docentes y credenciales
  - `M2-HISTORIAL_ACTIVIDAD/m2-historialactividad.py` — Consulta del historial de accesos
  - `M3-SEGURIDAD/m3_seguridad.py` — Login y administración de usuarios
  - `M4-CONEXION_PUERTA/hardware.py` — Comunicación con el hardware (ESP32/RFID)

## Base de datos

- `estudiantes`, `docentes` — catálogos principales
- `credenciales` — relaciona una tarjeta RFID con un estudiante o un docente
- `historial_accesos` — registra entradas por estudiante/docente
- `usuarios_admin` — cuentas del sistema (contraseñas con hash bcrypt)

## Contribuir

