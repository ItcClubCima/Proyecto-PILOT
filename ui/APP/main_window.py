"""
ui/APP/main_window.py

Ventana principal de la aplicación: pestañas de Estudiantes, Docentes
e Historial, todo conectado a la base de datos real vía core/.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QTabWidget, QFrame,
    QHeaderView, QComboBox, QMessageBox,
)
from PySide6.QtCore import Qt

from core.estudiantes import Gestion_Estudiantes
from core.docentes import Gestion_Docentes
from core.historial import Gestion_Historial
from core.config import NOMBRE_APP
from ui.m3_seguridad.m3_seguridad import TabUsuarios


# --- Widget reutilizable: formulario simple de 3 campos + botón ---

class _FormularioAlta(QFrame):
    def __init__(self, campos, texto_boton, on_submit):
        super().__init__()
        self.setProperty("tarjeta", True)
        self._inputs = {}
        self._on_submit = on_submit

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        for clave, placeholder in campos:
            campo = QLineEdit()
            campo.setPlaceholderText(placeholder)
            campo.returnPressed.connect(self._submit)  # Enter también registra
            self._inputs[clave] = campo
            layout.addWidget(campo)

        boton = QPushButton(texto_boton)
        boton.clicked.connect(self._submit)
        layout.addWidget(boton)

    def _submit(self):
        valores = {k: v.text().strip() for k, v in self._inputs.items()}
        self._on_submit(valores)

    def limpiar(self):
        for campo in self._inputs.values():
            campo.clear()


def _tabla_basica(encabezados):
    tabla = QTableWidget()
    tabla.setColumnCount(len(encabezados))
    tabla.setHorizontalHeaderLabels(encabezados)
    tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    tabla.setEditTriggers(QTableWidget.NoEditTriggers)
    tabla.setSelectionBehavior(QTableWidget.SelectRows)
    tabla.verticalHeader().setVisible(False)
    tabla.setSortingEnabled(True)  # clic en encabezado = ordenar
    return tabla


def _barra_busqueda(placeholder, on_texto_cambia, on_ver_todo):
    contenedor = QHBoxLayout()
    input_busqueda = QLineEdit()
    input_busqueda.setPlaceholderText(placeholder)
    input_busqueda.textChanged.connect(on_texto_cambia)
    boton_ver_todo = QPushButton("Ver todo")
    boton_ver_todo.setProperty("secundario", True)
    boton_ver_todo.clicked.connect(on_ver_todo)
    contenedor.addWidget(input_busqueda)
    contenedor.addWidget(boton_ver_todo)
    return contenedor, input_busqueda


# --- Pestaña: Estudiantes ---

class TabEstudiantes(QWidget):
    def __init__(self):
        super().__init__()
        self.gestor = Gestion_Estudiantes()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        titulo = QLabel("Estudiantes")
        titulo.setProperty("rol", "titulo")

        self.formulario = _FormularioAlta(
            campos=[
                ("num_control", "N° de Control"),
                ("nombre", "Nombre completo"),
                ("carrera", "Carrera"),
            ],
            texto_boton="Registrar",
            on_submit=self._registrar,
        )

        barra_busqueda, self.input_busqueda = _barra_busqueda(
            "Buscar por nombre, N° de control o carrera...",
            self._buscar,
            self.refrescar,
        )

        self.tabla = _tabla_basica(["ID", "N° Control", "Nombre", "Carrera", "Estatus", "Registrado"])

        barra_acciones = QHBoxLayout()
        self.combo_estatus = QComboBox()
        self.combo_estatus.addItems(["activo", "inactivo", "eliminado"])
        boton_estatus = QPushButton("Cambiar estatus del seleccionado")
        boton_estatus.setProperty("secundario", True)
        boton_estatus.clicked.connect(self._cambiar_estatus)
        barra_acciones.addWidget(self.combo_estatus)
        barra_acciones.addWidget(boton_estatus)
        barra_acciones.addStretch()

        layout.addWidget(titulo)
        layout.addWidget(self.formulario)
        layout.addLayout(barra_busqueda)
        layout.addLayout(barra_acciones)
        layout.addWidget(self.tabla)

        self.refrescar()

    def refrescar(self):
        self.input_busqueda.blockSignals(True)
        self.input_busqueda.clear()
        self.input_busqueda.blockSignals(False)
        self._llenar_tabla(self.gestor.lista_estudiantes())

    def _buscar(self, texto):
        if texto.strip():
            self._llenar_tabla(self.gestor.buscar(texto.strip()))
        else:
            self._llenar_tabla(self.gestor.lista_estudiantes())

    def _llenar_tabla(self, estudiantes):
        self.tabla.setSortingEnabled(False)
        self.tabla.setRowCount(len(estudiantes))
        for fila, est in enumerate(estudiantes):
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(est["id"])))
            self.tabla.setItem(fila, 1, QTableWidgetItem(est["num_control"]))
            self.tabla.setItem(fila, 2, QTableWidgetItem(est["nombre"]))
            self.tabla.setItem(fila, 3, QTableWidgetItem(est["carrera"] or ""))
            self.tabla.setItem(fila, 4, QTableWidgetItem(est["estatus"]))
            self.tabla.setItem(fila, 5, QTableWidgetItem(str(est["fecha_registro"])))
        self.tabla.setSortingEnabled(True)

    def _registrar(self, valores):
        if not all(valores.values()):
            QMessageBox.warning(self, "Datos incompletos", "Todos los campos son obligatorios.")
            return
        ok, msg = self.gestor.registro_estudiante(
            valores["num_control"], valores["nombre"], valores["carrera"]
        )
        if ok:
            self.formulario.limpiar()
            self.refrescar()
        else:
            QMessageBox.warning(self, "No se pudo registrar", msg)

    def _cambiar_estatus(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.information(self, "Nada seleccionado", "Selecciona un estudiante de la tabla primero.")
            return
        num_control = self.tabla.item(fila, 1).text()
        nombre = self.tabla.item(fila, 2).text()
        nuevo_estatus = self.combo_estatus.currentText()

        confirmacion = QMessageBox.question(
            self, "Confirmar cambio",
            f"¿Cambiar el estatus de '{nombre}' a '{nuevo_estatus}'?",
        )
        if confirmacion != QMessageBox.Yes:
            return

        ok, msg = self.gestor.cambiar_estatus(num_control, nuevo_estatus)
        if ok:
            self.refrescar()
        else:
            QMessageBox.warning(self, "No se pudo actualizar", msg)


# --- Pestaña: Docentes ---

class TabDocentes(QWidget):
    def __init__(self):
        super().__init__()
        self.gestor = Gestion_Docentes()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        titulo = QLabel("Docentes")
        titulo.setProperty("rol", "titulo")

        self.formulario = _FormularioAlta(
            campos=[
                ("rfc", "RFC"),
                ("nombre", "Nombre completo"),
                ("departamento", "Departamento"),
            ],
            texto_boton="Registrar",
            on_submit=self._registrar,
        )

        barra_busqueda, self.input_busqueda = _barra_busqueda(
            "Buscar por nombre, RFC o departamento...",
            self._buscar,
            self.refrescar,
        )

        self.tabla = _tabla_basica(["ID", "RFC", "Nombre", "Departamento", "Estatus", "Registrado"])

        barra_acciones = QHBoxLayout()
        self.combo_estatus = QComboBox()
        self.combo_estatus.addItems(["activo", "inactivo", "eliminado"])
        boton_estatus = QPushButton("Cambiar estatus del seleccionado")
        boton_estatus.setProperty("secundario", True)
        boton_estatus.clicked.connect(self._cambiar_estatus)
        barra_acciones.addWidget(self.combo_estatus)
        barra_acciones.addWidget(boton_estatus)
        barra_acciones.addStretch()

        layout.addWidget(titulo)
        layout.addWidget(self.formulario)
        layout.addLayout(barra_busqueda)
        layout.addLayout(barra_acciones)
        layout.addWidget(self.tabla)

        self.refrescar()

    def refrescar(self):
        self.input_busqueda.blockSignals(True)
        self.input_busqueda.clear()
        self.input_busqueda.blockSignals(False)
        self._llenar_tabla(self.gestor.lista_docentes())

    def _buscar(self, texto):
        if texto.strip():
            self._llenar_tabla(self.gestor.buscar(texto.strip()))
        else:
            self._llenar_tabla(self.gestor.lista_docentes())

    def _llenar_tabla(self, docentes):
        self.tabla.setSortingEnabled(False)
        self.tabla.setRowCount(len(docentes))
        for fila, doc in enumerate(docentes):
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(doc["id"])))
            self.tabla.setItem(fila, 1, QTableWidgetItem(doc["RFC"]))
            self.tabla.setItem(fila, 2, QTableWidgetItem(doc["nombre"]))
            self.tabla.setItem(fila, 3, QTableWidgetItem(doc["departamento"] or ""))
            self.tabla.setItem(fila, 4, QTableWidgetItem(doc["estatus"]))
            self.tabla.setItem(fila, 5, QTableWidgetItem(str(doc["fecha_registro"])))
        self.tabla.setSortingEnabled(True)

    def _registrar(self, valores):
        if not all(valores.values()):
            QMessageBox.warning(self, "Datos incompletos", "Todos los campos son obligatorios.")
            return
        ok, msg = self.gestor.registro_docente(
            valores["rfc"], valores["nombre"], valores["departamento"]
        )
        if ok:
            self.formulario.limpiar()
            self.refrescar()
        else:
            QMessageBox.warning(self, "No se pudo registrar", msg)

    def _cambiar_estatus(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.information(self, "Nada seleccionado", "Selecciona un docente de la tabla primero.")
            return
        rfc = self.tabla.item(fila, 1).text()
        nombre = self.tabla.item(fila, 2).text()
        nuevo_estatus = self.combo_estatus.currentText()

        confirmacion = QMessageBox.question(
            self, "Confirmar cambio",
            f"¿Cambiar el estatus de '{nombre}' a '{nuevo_estatus}'?",
        )
        if confirmacion != QMessageBox.Yes:
            return

        ok, msg = self.gestor.cambiar_estatus(rfc, nuevo_estatus)
        if ok:
            self.refrescar()
        else:
            QMessageBox.warning(self, "No se pudo actualizar", msg)


# --- Pestaña: Historial ---

class TabHistorial(QWidget):
    def __init__(self):
        super().__init__()
        self.gestor = Gestion_Historial()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        titulo = QLabel("Historial de actividad")
        titulo.setProperty("rol", "titulo")

        barra_busqueda, self.input_busqueda = _barra_busqueda(
            "Buscar por nombre...",
            self._buscar,
            self.refrescar,
        )

        self.tabla = _tabla_basica(["ID", "Nombre", "Fecha y hora"])

        layout.addWidget(titulo)
        layout.addLayout(barra_busqueda)
        layout.addWidget(self.tabla)

        self.refrescar()

    def refrescar(self):
        self.input_busqueda.blockSignals(True)
        self.input_busqueda.clear()
        self.input_busqueda.blockSignals(False)
        self._llenar_tabla(self.gestor.listar_historial())

    def _buscar(self, texto):
        if texto.strip():
            self._llenar_tabla(self.gestor.buscar_por_nombre(texto.strip()))
        else:
            self._llenar_tabla(self.gestor.listar_historial())

    def _llenar_tabla(self, registros):
        self.tabla.setSortingEnabled(False)
        self.tabla.setRowCount(len(registros))
        for fila, r in enumerate(registros):
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(r["id"])))
            self.tabla.setItem(fila, 1, QTableWidgetItem(r["nombre"]))
            self.tabla.setItem(fila, 2, QTableWidgetItem(str(r["hora_entrada"])))
        self.tabla.setSortingEnabled(True)


# --- Ventana principal ---

class MainWindow(QMainWindow):
    def __init__(self, sesion):
        # La sesión es obligatoria: la ventana principal no se puede abrir sin login (M3)
        super().__init__()
        self.setWindowTitle(f"{NOMBRE_APP} — {sesion['usuario']} ({sesion['rol']})")
        self.resize(900, 600)

        contenedor = QWidget()
        layout = QVBoxLayout(contenedor)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(10)

        pestañas = QTabWidget()
        pestañas.addTab(TabEstudiantes(), "Estudiantes")
        pestañas.addTab(TabDocentes(), "Docentes")
        pestañas.addTab(TabHistorial(), "Historial")
        if sesion["rol"] == "SUPERADMIN":
            pestañas.addTab(TabUsuarios(sesion), "Usuarios")

        layout.addWidget(pestañas)

        self.setCentralWidget(contenedor)