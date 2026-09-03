from datetime import datetime

class Estudiantes: 
    def __init__(self, id_estudiante, num_control, nombre, carrera, estatus="activo"):
        self.id = id_estudiante
        self.num_control = num_control
        self.nombre = nombre
        self.carrera = carrera
        self.estatus = estatus
        self.fecha_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def a_diccionario(self):
        return {
            "id": self.id,
            "Num Control": self.num_control,
            "Nombre": self.nombre,
            "Carrera": self.carrera,
            "Estatus": self.estatus,
            "Fecha Registro": self.fecha_registro
        }


class Docente:
    def __init__(self, id_docente, rfc, nombre, departamento, estatus="activo"):
        self.id = id_docente
        self.rfc = rfc
        self.nombre = nombre
        self.departamento = departamento
        self.estatus = estatus
        self.fecha_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def a_diccionario(self):
        return {
            "id": self.id,
            "RFC": self.rfc,
            "Nombre": self.nombre,
            "Departamento": self.departamento,
            "Estatus": self.estatus,
            "Fecha Registro": self.fecha_registro
        }


# --- MÓDULOS DE GESTIÓN ---

class Gestion_Docentes:
    def __init__(self):
        self.docentes = []
        self.contador_id = 1

    def registro_docente(self, rfc, nombre, departamento):
        rfc_format = rfc.upper()
        for doc in self.docentes:
            if doc.rfc == rfc_format:
                print(f"\n[!] Error: El RFC '{rfc_format}' ya está registrado.")
                return False

        nuevo_id = self.contador_id
        nuevo_docente = Docente(nuevo_id, rfc_format, nombre, departamento)
        self.docentes.append(nuevo_docente)
        self.contador_id += 1

        print(f"\n[✓] Docente '{nombre}' registrado con éxito (ID: {nuevo_id}).")
        return True

    def lista_docentes(self):
        if not self.docentes:
            print("\n[i] No hay docentes registrados.")
            return

        print("\n" + "="*95)
        print(f"{'ID':<5} | {'RFC':<15} | {'Nombre Completo':<25} | {'Departamento':<20} | {'Estatus':<10} | {'Fecha Registro'}")
        print("="*95)
        for doc in self.docentes:
            print(f"{doc.id:<5} | {doc.rfc:<15} | {doc.nombre:<25} | {doc.departamento:<20} | {doc.estatus:<10} | {doc.fecha_registro}")
        print("="*95)

    def cambiar_estatus(self, identificador, nuevo_estatus):
        for doc in self.docentes:
            if str(doc.id) == str(identificador) or doc.rfc == str(identificador).upper():
                doc.estatus = nuevo_estatus.lower()
                print(f"\n[✓] Estatus de '{doc.nombre}' actualizado a '{nuevo_estatus}'.")
                return True
        print(f"\n[!] Error: Docente '{identificador}' no encontrado.")
        return False


class Gestion_Estudiantes:
    def __init__(self):
        self.estudiantes = []
        self.contador_id = 1

    def registro_estudiante(self, num_control, nombre, carrera):
        for est in self.estudiantes:
            if est.num_control == num_control:
                print(f"\n[!] Error: El N° de Control '{num_control}' ya está registrado.")
                return False

        nuevo_id = self.contador_id
        nuevo_estudiante = Estudiantes(nuevo_id, num_control, nombre, carrera)
        self.estudiantes.append(nuevo_estudiante)
        self.contador_id += 1

        print(f"\n[✓] Estudiante '{nombre}' registrado con éxito (ID: {nuevo_id}).")
        return True

    def lista_estudiantes(self):
        if not self.estudiantes:
            print("\n[i] No hay estudiantes registrados en el sistema.")
            return

        print("\n" + "="*95)
        print(f"{'ID':<5} | {'N° Control':<12} | {'Nombre Completo':<25} | {'Carrera':<20} | {'Estatus':<8} | {'Fecha Registro'}")
        print("="*95)
        for est in self.estudiantes:
            print(f"{est.id:<5} | {est.num_control:<12} | {est.nombre:<25} | {est.carrera:<20} | {est.estatus:<8} | {est.fecha_registro}")
        print("="*95)

    def cambiar_estatus(self, identificador, nuevo_estatus):
        for est in self.estudiantes:
            if str(est.id) == str(identificador) or est.num_control == str(identificador):
                estatus_validos = ["activo", "inactivo", "eliminado"]
                nuevo_estatus_lower = nuevo_estatus.lower()
                if nuevo_estatus_lower not in estatus_validos:
                    print(f"\n[!] Error: Estatus no válido. Opciones permitidas: {', '.join(estatus_validos)}")
                    return False
                
                est.estatus = nuevo_estatus_lower
                print(f"\n[✓] Estatus de '{est.nombre}' actualizado a '{nuevo_estatus_lower}'.")
                return True

        print(f"\n[!] Error: No se encontró ningún estudiante con ID o N° Control '{identificador}'.")
        return False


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