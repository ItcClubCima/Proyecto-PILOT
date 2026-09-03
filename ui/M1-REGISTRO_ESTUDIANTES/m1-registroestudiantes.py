import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from core.db import get_connection

# --- MÓDULOS DE GESTIÓN ---

class Gestion_Docentes:
    """Antes esto guardaba todo en una lista en memoria (self.docentes).
    Ahora cada método habla directo con la base de datos (tabla 'docentes')."""

    def registro_docente(self, rfc, nombre, departamento):
        rfc_format = rfc.upper()
        conn = get_connection()
        try:
            existente = conn.execute(
                "SELECT id FROM docentes WHERE RFC = ?", (rfc_format,)
            ).fetchone()
            if existente:
                print(f"\n[!] Error: El RFC '{rfc_format}' ya está registrado.")
                return False

            conn.execute(
                "INSERT INTO docentes (RFC, nombre, departamento) VALUES (?, ?, ?)",
                (rfc_format, nombre, departamento),
            )
            conn.commit()
            print(f"\n[✓] Docente '{nombre}' registrado con éxito.")
            return True
        finally:
            conn.close()

    def lista_docentes(self):
        conn = get_connection()
        try:
            docentes = conn.execute(
                "SELECT id, RFC, nombre, departamento, estatus, fecha_registro FROM docentes"
            ).fetchall()
        finally:
            conn.close()

        if not docentes:
            print("\n[i] No hay docentes registrados.")
            return

        print("\n" + "=" * 95)
        print(f"{'ID':<5} | {'RFC':<15} | {'Nombre Completo':<25} | {'Departamento':<20} | {'Estatus':<10} | {'Fecha Registro'}")
        print("=" * 95)
        for doc in docentes:
            print(f"{doc['id']:<5} | {doc['RFC']:<15} | {doc['nombre']:<25} | {(doc['departamento'] or ''):<20} | {doc['estatus']:<10} | {doc['fecha_registro']}")
        print("=" * 95)

    def cambiar_estatus(self, identificador, nuevo_estatus):
        conn = get_connection()
        try:
            docente = conn.execute(
                "SELECT id, nombre FROM docentes WHERE id = ? OR RFC = ?",
                (identificador, str(identificador).upper()),
            ).fetchone()

            if not docente:
                print(f"\n[!] Error: Docente '{identificador}' no encontrado.")
                return False

            conn.execute(
                "UPDATE docentes SET estatus = ? WHERE id = ?",
                (nuevo_estatus.lower(), docente["id"]),
            )
            conn.commit()
            print(f"\n[✓] Estatus de '{docente['nombre']}' actualizado a '{nuevo_estatus}'.")
            return True
        finally:
            conn.close()


class Gestion_Estudiantes:
    """Igual que Gestion_Docentes: ya no usa self.estudiantes en memoria,
    todo se lee/escribe directo en la tabla 'estudiantes'."""

    def registro_estudiante(self, num_control, nombre, carrera):
        conn = get_connection()
        try:
            existente = conn.execute(
                "SELECT id FROM estudiantes WHERE num_control = ?", (num_control,)
            ).fetchone()
            if existente:
                print(f"\n[!] Error: El N° de Control '{num_control}' ya está registrado.")
                return False

            conn.execute(
                "INSERT INTO estudiantes (num_control, nombre, carrera) VALUES (?, ?, ?)",
                (num_control, nombre, carrera),
            )
            conn.commit()
            print(f"\n[✓] Estudiante '{nombre}' registrado con éxito.")
            return True
        finally:
            conn.close()

    def lista_estudiantes(self):
        conn = get_connection()
        try:
            estudiantes = conn.execute(
                "SELECT id, num_control, nombre, carrera, estatus, fecha_registro FROM estudiantes"
            ).fetchall()
        finally:
            conn.close()

        if not estudiantes:
            print("\n[i] No hay estudiantes registrados en el sistema.")
            return

        print("\n" + "=" * 95)
        print(f"{'ID':<5} | {'N° Control':<12} | {'Nombre Completo':<25} | {'Carrera':<20} | {'Estatus':<8} | {'Fecha Registro'}")
        print("=" * 95)
        for est in estudiantes:
            print(f"{est['id']:<5} | {est['num_control']:<12} | {est['nombre']:<25} | {(est['carrera'] or ''):<20} | {est['estatus']:<8} | {est['fecha_registro']}")
        print("=" * 95)

    def cambiar_estatus(self, identificador, nuevo_estatus):
        estatus_validos = ["activo", "inactivo", "eliminado"]
        nuevo_estatus_lower = nuevo_estatus.lower()
        if nuevo_estatus_lower not in estatus_validos:
            print(f"\n[!] Error: Estatus no válido. Opciones permitidas: {', '.join(estatus_validos)}")
            return False

        conn = get_connection()
        try:
            estudiante = conn.execute(
                "SELECT id, nombre FROM estudiantes WHERE id = ? OR num_control = ?",
                (identificador, str(identificador)),
            ).fetchone()

            if not estudiante:
                print(f"\n[!] Error: No se encontró ningún estudiante con ID o N° Control '{identificador}'.")
                return False

            conn.execute(
                "UPDATE estudiantes SET estatus = ? WHERE id = ?",
                (nuevo_estatus_lower, estudiante["id"]),
            )
            conn.commit()
            print(f"\n[✓] Estatus de '{estudiante['nombre']}' actualizado a '{nuevo_estatus_lower}'.")
            return True
        finally:
            conn.close()


# --- INTERFAZ DE CONSOLA ---

def menu_estudiantes(gestor_est):
    while True:
        print("\n--- SUBMÓDULO: ESTUDIANTES ---")
        print("1. Registrar estudiante (Alta)")
        print("2. Ver lista de estudiantes")
        print("3. Cambiar estatus (Activo/Inactivo/Eliminado)")
        print("4. Volver al menú principal")

        opc = input("Opción (1-4): ").strip()
        if opc == "1":
            nc = input("N° de Control: ").strip()
            nom = input("Nombre Completo: ").strip()
            car = input("Carrera: ").strip()
            if nc and nom and car:
                gestor_est.registro_estudiante(nc, nom, car)
            else:
                print("\n[!] Error: Todos los campos son obligatorios.")
        elif opc == "2":
            gestor_est.lista_estudiantes()
        elif opc == "3":
            ide = input("ID o N° Control: ").strip()
            print("1. Activo | 2. Inactivo | 3. Eliminado")
            e_opc = input("Estatus (1-3): ").strip()
            est_map = {"1": "activo", "2": "inactivo", "3": "eliminado"}
            if ide and e_opc in est_map:
                gestor_est.cambiar_estatus(ide, est_map[e_opc])
            else:
                print("\n[!] Datos inválidos.")
        elif opc == "4":
            break


def menu_docentes(gestor_doc):
    while True:
        print("\n--- SUBMÓDULO: DOCENTES ---")
        print("1. Registrar docente (Alta)")
        print("2. Ver lista de docentes")
        print("3. Cambiar estatus (Activo/Inactivo/Eliminado)")
        print("4. Volver al menú principal")

        opc = input("Opción (1-4): ").strip()
        if opc == "1":
            rfc = input("RFC: ").strip()
            nom = input("Nombre Completo: ").strip()
            dep = input("Departamento: ").strip()
            if rfc and nom and dep:
                gestor_doc.registro_docente(rfc, nom, dep)
            else:
                print("\n[!] Error: Todos los campos son obligatorios.")
        elif opc == "2":
            gestor_doc.lista_docentes()
        elif opc == "3":
            ide = input("ID o RFC del docente: ").strip()
            print("1. Activo | 2. Inactivo | 3. Eliminado")
            e_opc = input("Estatus (1-3): ").strip()
            est_map = {"1": "activo", "2": "inactivo", "3": "eliminado"}
            if ide and e_opc in est_map:
                gestor_doc.cambiar_estatus(ide, est_map[e_opc])
            else:
                print("\n[!] Datos inválidos.")
        elif opc == "4":
            break


def menu_principal():
    gestor_estudiantes = Gestion_Estudiantes()
    gestor_docentes = Gestion_Docentes()

    while True:
        print("\n=== SISTEMA DE REGISTRO ESCOLAR ===")
        print("1. Gestión de Estudiantes")
        print("2. Gestión de Docentes")
        print("3. Salir")

        opcion = input("Seleccione un módulo (1-3): ").strip()

        if opcion == "1":
            menu_estudiantes(gestor_estudiantes)
        elif opcion == "2":
            menu_docentes(gestor_docentes)
        elif opcion == "3":
            print("\nSaliendo del sistema...")
            break
        else:
            print("\n[!] Opción no válida.")


if __name__ == "__main__":
    menu_principal()