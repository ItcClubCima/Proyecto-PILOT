from core.db import get_connection

ESTATUS_VALIDOS = ["activo", "inactivo", "eliminado"]


class Gestion_Docentes:
    def registro_docente(self, rfc, nombre, departamento):
        rfc_format = rfc.upper()
        conn = get_connection()
        try:
            existente = conn.execute(
                "SELECT id FROM docentes WHERE RFC = ?", (rfc_format,)
            ).fetchone()
            if existente:
                return False, f"El RFC '{rfc_format}' ya está registrado."

            conn.execute(
                "INSERT INTO docentes (RFC, nombre, departamento) VALUES (?, ?, ?)",
                (rfc_format, nombre, departamento),
            )
            conn.commit()
            return True, f"Docente '{nombre}' registrado con éxito."
        finally:
            conn.close()

    def lista_docentes(self):
        conn = get_connection()
        try:
            return conn.execute(
                "SELECT id, RFC, nombre, departamento, estatus, fecha_registro FROM docentes"
            ).fetchall()
        finally:
            conn.close()

    def buscar(self, texto):
        conn = get_connection()
        try:
            patron = f"%{texto}%"
            return conn.execute(
                "SELECT id, RFC, nombre, departamento, estatus, fecha_registro FROM docentes "
                "WHERE nombre LIKE ? OR RFC LIKE ? OR departamento LIKE ?",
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
            docente = conn.execute(
                "SELECT id, nombre FROM docentes WHERE id = ? OR RFC = ?",
                (identificador, str(identificador).upper()),
            ).fetchone()

            if not docente:
                return False, f"Docente '{identificador}' no encontrado."

            conn.execute(
                "UPDATE docentes SET estatus = ? WHERE id = ?",
                (nuevo_estatus_lower, docente["id"]),
            )
            conn.commit()
            return True, f"Estatus de '{docente['nombre']}' actualizado a '{nuevo_estatus_lower}'."
        finally:
            conn.close()