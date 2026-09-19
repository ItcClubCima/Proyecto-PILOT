import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from core.estudiantes import Gestion_Estudiantes
from core.docentes import Gestion_Docentes


# --- INTERFAZ DE CONSOLA ---
# La lógica de negocio vive en core/estudiantes.py y core/docentes.py.
# Este archivo solo maneja la interacción por consola.

def _imprimir_estudiantes(estudiantes):
    if not estudiantes:
        print("\n[i] No hay estudiantes registrados en el sistema.")
        return
    print("\n" + "=" * 95)
    print(f"{'ID':<5} | {'N° Control':<12} | {'Nombre Completo':<25} | {'Carrera':<20} | {'Estatus':<8} | {'Fecha Registro'}")
    print("=" * 95)
    for est in estudiantes:
        print(f"{est['id']:<5} | {est['num_control']:<12} | {est['nombre']:<25} | {(est['carrera'] or ''):<20} | {est['estatus']:<8} | {est['fecha_registro']}")
    print("=" * 95)


def _imprimir_docentes(docentes):
    if not docentes:
        print("\n[i] No hay docentes registrados.")
        return
    print("\n" + "=" * 95)
    print(f"{'ID':<5} | {'RFC':<15} | {'Nombre Completo':<25} | {'Departamento':<20} | {'Estatus':<10} | {'Fecha Registro'}")
    print("=" * 95)
    for doc in docentes:
        print(f"{doc['id']:<5} | {doc['RFC']:<15} | {doc['nombre']:<25} | {(doc['departamento'] or ''):<20} | {doc['estatus']:<10} | {doc['fecha_registro']}")
    print("=" * 95)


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
                ok, msg = gestor_est.registro_estudiante(nc, nom, car)
                print(f"\n[{'✓' if ok else '!'}] {msg}")
            else:
                print("\n[!] Error: Todos los campos son obligatorios.")
        elif opc == "2":
            _imprimir_estudiantes(gestor_est.lista_estudiantes())
        elif opc == "3":
            ide = input("ID o N° Control: ").strip()
            print("1. Activo | 2. Inactivo | 3. Eliminado")
            e_opc = input("Estatus (1-3): ").strip()
            est_map = {"1": "activo", "2": "inactivo", "3": "eliminado"}
            if ide and e_opc in est_map:
                ok, msg = gestor_est.cambiar_estatus(ide, est_map[e_opc])
                print(f"\n[{'✓' if ok else '!'}] {msg}")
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
                ok, msg = gestor_doc.registro_docente(rfc, nom, dep)
                print(f"\n[{'✓' if ok else '!'}] {msg}")
            else:
                print("\n[!] Error: Todos los campos son obligatorios.")
        elif opc == "2":
            _imprimir_docentes(gestor_doc.lista_docentes())
        elif opc == "3":
            ide = input("ID o RFC del docente: ").strip()
            print("1. Activo | 2. Inactivo | 3. Eliminado")
            e_opc = input("Estatus (1-3): ").strip()
            est_map = {"1": "activo", "2": "inactivo", "3": "eliminado"}
            if ide and e_opc in est_map:
                ok, msg = gestor_doc.cambiar_estatus(ide, est_map[e_opc])
                print(f"\n[{'✓' if ok else '!'}] {msg}")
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