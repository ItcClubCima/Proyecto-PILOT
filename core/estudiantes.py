from core.db import get_connection

ESTATUS_VALIDOS = ["activo", "inactivo", "eliminado"]


class Gestion_Estudiantes:
    def registro_estudiante(self, num_control, nombre, carrera):
        conn = get_connection()
        try:
            existente = conn.execute(
                "SELECT id FROM estudiantes WHERE num_control = ?", (num_control,)
            ).fetchone()
            if existente:
                return False, f"El N° de Control '{num_control}' ya está registrado."

            conn.execute(
                "INSERT INTO estudiantes (num_control, nombre, carrera) VALUES (?, ?, ?)",
                (num_control, nombre, carrera),
            )
            conn.commit()
            return True, f"Estudiante '{nombre}' registrado con éxito."
        finally:
            conn.close()

    def lista_estudiantes(self):
        conn = get_connection()
        try:
            return conn.execute(
                "SELECT id, num_control, nombre, carrera, estatus, fecha_registro FROM estudiantes"
            ).fetchall()
        finally:
            conn.close()

    def buscar(self, texto):
        conn = get_connection()
        try:
            patron = f"%{texto}%"
            return conn.execute(
                "SELECT id, num_control, nombre, carrera, estatus, fecha_registro FROM estudiantes "
                "WHERE nombre LIKE ? OR num_control LIKE ? OR carrera LIKE ?",
                (patron, patron, patron),
            ).fetchall()
        finally:
            conn.close()

    def cambiar_estatus(self, identificador, nuevo_estatus):
        nuevo_estatus_lower = nuevo_estatus.lower()
        if nuevo_estatus_lower not in ESTATUS_VALIDOS:
            return False, f"Estatus no válido. Opciones: {', '.join(ESTATUS_VALIDOS)}"

        conn = get_connection()
        try:
            estudiante = conn.execute(
                "SELECT id, nombre FROM estudiantes WHERE id = ? OR num_control = ?",
                (identificador, str(identificador)),
            ).fetchone()

            if not estudiante:
                return False, f"No se encontró ningún estudiante con ID o N° Control '{identificador}'."

            conn.execute(
                "UPDATE estudiantes SET estatus = ? WHERE id = ?",
                (nuevo_estatus_lower, estudiante["id"]),
            )
            conn.commit()
            return True, f"Estatus de '{estudiante['nombre']}' actualizado a '{nuevo_estatus_lower}'."
        finally:
            conn.close()