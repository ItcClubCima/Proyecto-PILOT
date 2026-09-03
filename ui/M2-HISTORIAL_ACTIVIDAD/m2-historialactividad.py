import sys
from pathlib import Path

# Permite correr este archivo directamente (python ui/M2.../archivo.py)
# sin importar desde qué carpeta se ejecute.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from core.db import get_connection


# --- MÓDULO DE GESTIÓN ---

class Gestion_Historial:
    """Lee y escribe directo en la tabla 'historial_accesos'.
    registrar_acceso() es la función que, más adelante, M4 va a llamar
    cada vez que el ESP32 valide una tarjeta RFID."""

    def registrar_acceso(self, nombre):
        conn = get_connection()
        try:
            conn.execute(
                "INSERT INTO historial_accesos (nombre) VALUES (?)",
                (nombre,),
            )
            conn.commit()
            print(f"\n[✓] Acceso registrado para '{nombre}'.")
            return True
        finally:
            conn.close()

    def listar_historial(self, limite=50):
        conn = get_connection()
        try:
            registros = conn.execute(
                "SELECT id, nombre, hora_entrada FROM historial_accesos "
                "ORDER BY hora_entrada DESC LIMIT ?",
                (limite,),
            ).fetchall()
        finally:
            conn.close()
        self._imprimir(registros)

    def buscar_por_nombre(self, texto):
        conn = get_connection()
        try:
            registros = conn.execute(
                "SELECT id, nombre, hora_entrada FROM historial_accesos "
                "WHERE nombre LIKE ? ORDER BY hora_entrada DESC",
                (f"%{texto}%",),
            ).fetchall()
        finally:
            conn.close()
        self._imprimir(registros)

    def filtrar_por_fecha(self, fecha):
        """fecha en formato YYYY-MM-DD"""
        conn = get_connection()
        try:
            registros = conn.execute(
                "SELECT id, nombre, hora_entrada FROM historial_accesos "
                "WHERE date(hora_entrada) = ? ORDER BY hora_entrada DESC",
                (fecha,),
            ).fetchall()
        finally:
            conn.close()
        self._imprimir(registros)

    def _imprimir(self, registros):
        if not registros:
            print("\n[i] No hay registros de acceso que mostrar.")
            return

        print("\n" + "=" * 70)
        print(f"{'ID':<5} | {'Nombre':<35} | {'Fecha y Hora'}")
        print("=" * 70)
        for r in registros:
            print(f"{r['id']:<5} | {r['nombre']:<35} | {r['hora_entrada']}")
        print("=" * 70)


# --- INTERFAZ DE CONSOLA ---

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
                gestor_hist.registrar_acceso(nom)
            else:
                print("\n[!] Error: El nombre es obligatorio.")
        elif opc == "2":
            gestor_hist.listar_historial()
        elif opc == "3":
            texto = input("Nombre (o parte del nombre) a buscar: ").strip()
            if texto:
                gestor_hist.buscar_por_nombre(texto)
            else:
                print("\n[!] Error: Ingresa un texto para buscar.")
        elif opc == "4":
            fecha = input("Fecha (YYYY-MM-DD): ").strip()
            if fecha:
                gestor_hist.filtrar_por_fecha(fecha)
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