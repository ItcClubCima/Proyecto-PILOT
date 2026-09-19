import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from core.historial import Gestion_Historial


def _imprimir(registros):
    if not registros:
        print("\n[i] No hay registros de acceso que mostrar.")
        return
    print("\n" + "=" * 70)
    print(f"{'ID':<5} | {'Nombre':<35} | {'Fecha y Hora'}")
    print("=" * 70)
    for r in registros:
        print(f"{r['id']:<5} | {r['nombre']:<35} | {r['hora_entrada']}")
    print("=" * 70)


def menu_historial(gestor_hist):
    while True:
        print("\n--- SUBMÓDULO: HISTORIAL DE ACTIVIDAD ---")
        print("1. Registrar acceso manual (prueba)")
        print("2. Ver historial completo (últimos 50)")
        print("3. Buscar por nombre")
        print("4. Filtrar por fecha (YYYY-MM-DD)")
        print("5. Volver al menú principal")

        opc = input("Opción (1-5): ").strip()
        if opc == "1":
            nom = input("Nombre de la persona: ").strip()
            if nom:
                ok, msg = gestor_hist.registrar_acceso(nom)
                print(f"\n[{'✓' if ok else '!'}] {msg}")
            else:
                print("\n[!] Error: El nombre es obligatorio.")
        elif opc == "2":
            _imprimir(gestor_hist.listar_historial())
        elif opc == "3":
            texto = input("Nombre (o parte del nombre) a buscar: ").strip()
            if texto:
                _imprimir(gestor_hist.buscar_por_nombre(texto))
            else:
                print("\n[!] Error: Ingresa un texto para buscar.")
        elif opc == "4":
            fecha = input("Fecha (YYYY-MM-DD): ").strip()
            if fecha:
                _imprimir(gestor_hist.filtrar_por_fecha(fecha))
            else:
                print("\n[!] Error: Ingresa una fecha.")
        elif opc == "5":
            break
        else:
            print("\n[!] Opción no válida.")


def menu_principal():
    gestor_historial = Gestion_Historial()

    while True:
        print("\n=== MÓDULO DE HISTORIAL DE ACTIVIDAD ===")
        print("1. Ver / Registrar Historial")
        print("2. Salir")

        opcion = input("Seleccione una opción (1-2): ").strip()

        if opcion == "1":
            menu_historial(gestor_historial)
        elif opcion == "2":
            print("\nSaliendo del sistema...")
            break
        else:
            print("\n[!] Opción no válida.")


if __name__ == "__main__":
    menu_principal()