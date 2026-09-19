"""
ui/m3_seguridad/m3_seguridad.py

Front end del módulo M3 (Seguridad): ventana de login y pestaña de
administración de usuarios. Es solo interfaz: toda la lógica vive en
core/seguridad.py (Gestion_Seguridad) y los colores en core/theme.py.

- LoginWindow  -> pide usuario/contraseña y emite `login_exitoso(sesion)`
                  con el dict {usuario, rol} que devuelve Gestion_Seguridad.login.
- TabUsuarios  -> crear usuarios, cambiar rol o contraseña y eliminar.
                  Solo funciona para SUPERADMIN (la restricción se aplica
                  aquí, en la capa de UI, como indica core/seguridad.py).

Prueba aislada del módulo:  python ui/m3_seguridad/m3_seguridad.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QFrame, QHeaderView, QComboBox,
    QMessageBox, QInputDialog,
)
from PySide6.QtCore import Qt, Signal

from core.seguridad import Gestion_Seguridad, ROLES_VALIDOS
from core.config import NOMBRE_APP


def _mostrar_mensaje(etiqueta, texto, estado):
    """Muestra un mensaje en una QLabel usando los estilos QSS de
    core/theme.py (estado = 'exito' o 'error')."""
    etiqueta.setProperty("estado", estado)
    etiqueta.setMinimumHeight(42)  # deja respirar al texto dentro del recuadro
    etiqueta.style().unpolish(etiqueta)
    etiqueta.style().polish(etiqueta)
    etiqueta.setText(texto)
    etiqueta.show()


# --- Ventana de login ---

class LoginWindow(QWidget):
    """Pantalla de inicio de sesión. Al validar las credenciales emite
    `login_exitoso` con {usuario, rol}; quien la usa decide qué abrir."""

    login_exitoso = Signal(dict)

    def __init__(self):
        super().__init__()
        self.gestor = Gestion_Seguridad()
        self.setWindowTitle(f"{NOMBRE_APP} — Iniciar sesión")
        self.setFixedSize(460, 430)

        raiz = QVBoxLayout(self)
        raiz.setContentsMargins(40, 30, 40, 30)
        raiz.setSpacing(6)
        raiz.addStretch()

        titulo = QLabel(NOMBRE_APP)
        titulo.setProperty("rol", "titulo")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setWordWrap(True)

        subtitulo = QLabel("Inicia sesión para continuar")
        subtitulo.setProperty("rol", "secundario")
        subtitulo.setAlignment(Qt.AlignCenter)

        raiz.addWidget(titulo)
        raiz.addWidget(subtitulo)
        raiz.addSpacing(14)

        tarjeta = QFrame()
        tarjeta.setProperty("tarjeta", True)
        capa = QVBoxLayout(tarjeta)
        capa.setContentsMargins(22, 22, 22, 22)
        capa.setSpacing(12)

        self.input_usuario = QLineEdit()
        self.input_usuario.setPlaceholderText("Usuario")

        self.input_password = QLineEdit()
        self.input_password.setPlaceholderText("Contraseña")
        self.input_password.setEchoMode(QLineEdit.Password)

        self.mensaje = QLabel()
        self.mensaje.setWordWrap(True)
        self.mensaje.hide()

        self.boton_login = QPushButton("Iniciar sesión")
        self.boton_login.clicked.connect(self._intentar_login)

        # Enter en usuario salta a contraseña; Enter en contraseña inicia sesión
        self.input_usuario.returnPressed.connect(self.input_password.setFocus)
        self.input_password.returnPressed.connect(self._intentar_login)

        capa.addWidget(self.input_usuario)
        capa.addWidget(self.input_password)
        capa.addWidget(self.mensaje)
        capa.addWidget(self.boton_login)

        raiz.addWidget(tarjeta)
        raiz.addStretch()

        self.input_usuario.setFocus()

    def _mostrar_error(self, texto):
        _mostrar_mensaje(self.mensaje, texto, "error")

    def _intentar_login(self):
        usuario = self.input_usuario.text().strip()
        password = self.input_password.text()

        if not usuario or not password:
            self._mostrar_error("Usuario y contraseña son obligatorios.")
            return

        sesion = self.gestor.login(usuario, password)
        self.input_password.clear()

        if sesion is None:
            self._mostrar_error("Usuario o contraseña incorrectos.")
            self.input_password.setFocus()
            return

        self.mensaje.hide()
        self.login_exitoso.emit(sesion)


# --- Pestaña: Usuarios (administración) ---

class TabUsuarios(QWidget):
    """Administración de usuarios del sistema. Recibe la sesión activa
    ({usuario, rol}) que emitió LoginWindow."""

    def __init__(self, sesion):
        super().__init__()
        self.gestor = Gestion_Seguridad()
        self.sesion = sesion

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        titulo = QLabel("Usuarios del sistema")
        titulo.setProperty("rol", "titulo")
        layout.addWidget(titulo)

        # Solo un SUPERADMIN puede administrar usuarios
        if sesion.get("rol") != "SUPERADMIN":
            aviso = QLabel("Solo un SUPERADMIN puede administrar usuarios.")
            aviso.setProperty("rol", "secundario")
            layout.addWidget(aviso)
            layout.addStretch()
            return

        # Formulario de alta
        formulario = QFrame()
        formulario.setProperty("tarjeta", True)
        capa_form = QHBoxLayout(formulario)
        capa_form.setContentsMargins(16, 14, 16, 14)
        capa_form.setSpacing(10)

        self.input_usuario = QLineEdit()
        self.input_usuario.setPlaceholderText("Usuario")
        self.input_password = QLineEdit()
        self.input_password.setPlaceholderText("Contraseña (mín. 6 caracteres)")
        self.input_password.setEchoMode(QLineEdit.Password)
        self.combo_rol_alta = QComboBox()
        self.combo_rol_alta.addItems(ROLES_VALIDOS)
        boton_crear = QPushButton("Crear usuario")

        self.input_usuario.returnPressed.connect(self.input_password.setFocus)
        self.input_password.returnPressed.connect(self._crear)
        boton_crear.clicked.connect(self._crear)

        capa_form.addWidget(self.input_usuario)
        capa_form.addWidget(self.input_password)
        capa_form.addWidget(self.combo_rol_alta)
        capa_form.addWidget(boton_crear)

        # Mensaje de resultado (éxito / error)
        self.mensaje = QLabel()
        self.mensaje.setWordWrap(True)
        self.mensaje.hide()

        # Tabla
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(3)
        self.tabla.setHorizontalHeaderLabels(["ID", "Usuario", "Rol"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabla.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tabla.setSelectionBehavior(QTableWidget.SelectRows)
        self.tabla.setSelectionMode(QTableWidget.SingleSelection)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setSortingEnabled(True)

        # Acciones sobre el usuario seleccionado
        barra_acciones = QHBoxLayout()
        self.combo_rol = QComboBox()
        self.combo_rol.addItems(ROLES_VALIDOS)
        boton_rol = QPushButton("Cambiar rol del seleccionado")
        boton_rol.setProperty("secundario", True)
        boton_rol.clicked.connect(self._cambiar_rol)
        boton_password = QPushButton("Cambiar contraseña")
        boton_password.setProperty("secundario", True)
        boton_password.clicked.connect(self._cambiar_password)
        boton_eliminar = QPushButton("Eliminar seleccionado")
        boton_eliminar.setProperty("secundario", True)
        boton_eliminar.clicked.connect(self._eliminar)
        barra_acciones.addWidget(self.combo_rol)
        barra_acciones.addWidget(boton_rol)
        barra_acciones.addWidget(boton_password)
        barra_acciones.addWidget(boton_eliminar)
        barra_acciones.addStretch()

        layout.addWidget(formulario)
        layout.addWidget(self.mensaje)
        layout.addLayout(barra_acciones)
        layout.addWidget(self.tabla)

        self.refrescar()

    # --- Datos ---

    def refrescar(self):
        usuarios = self.gestor.listar_usuarios()
        actual = self.sesion.get("usuario")
        self.tabla.setSortingEnabled(False)
        self.tabla.setRowCount(len(usuarios))
        for fila, u in enumerate(usuarios):
            nombre = u["usuario"]
            texto = f"{nombre}  (sesión actual)" if nombre == actual else nombre
            item_usuario = QTableWidgetItem(texto)
            item_usuario.setData(Qt.UserRole, nombre)  # nombre real, sin la etiqueta
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(u["id"])))
            self.tabla.setItem(fila, 1, item_usuario)
            self.tabla.setItem(fila, 2, QTableWidgetItem(u["rol"]))
        self.tabla.setSortingEnabled(True)

    def _usuario_seleccionado(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            _mostrar_mensaje(self.mensaje, "Selecciona un usuario de la tabla primero.", "error")
            return None
        return self.tabla.item(fila, 1).data(Qt.UserRole)

    def _resultado(self, ok, msg):
        _mostrar_mensaje(self.mensaje, msg, "exito" if ok else "error")
        if ok:
            self.refrescar()

    # --- Acciones ---

    def _crear(self):
        usuario = self.input_usuario.text().strip()
        password = self.input_password.text()
        rol = self.combo_rol_alta.currentText()

        if not usuario or not password:
            _mostrar_mensaje(self.mensaje, "Usuario y contraseña son obligatorios.", "error")
            return

        ok, msg = self.gestor.crear_usuario(usuario, password, rol)
        if ok:
            self.input_usuario.clear()
            self.input_password.clear()
        self._resultado(ok, msg)

    def _cambiar_rol(self):
        usuario = self._usuario_seleccionado()
        if usuario is None:
            return
        if usuario == self.sesion.get("usuario"):
            _mostrar_mensaje(
                self.mensaje,
                "No puedes cambiar tu propio rol mientras tienes sesión iniciada.",
                "error",
            )
            return

        nuevo_rol = self.combo_rol.currentText()
        confirmacion = QMessageBox.question(
            self, "Confirmar cambio",
            f"¿Cambiar el rol de '{usuario}' a '{nuevo_rol}'?",
        )
        if confirmacion != QMessageBox.Yes:
            return
        self._resultado(*self.gestor.cambiar_rol(usuario, nuevo_rol))

    def _cambiar_password(self):
        usuario = self._usuario_seleccionado()
        if usuario is None:
            return
        nueva, aceptado = QInputDialog.getText(
            self, "Cambiar contraseña",
            f"Nueva contraseña para '{usuario}':",
            QLineEdit.Password,
        )
        if not aceptado or not nueva:
            return
        self._resultado(*self.gestor.cambiar_password(usuario, nueva))

    def _eliminar(self):
        usuario = self._usuario_seleccionado()
        if usuario is None:
            return
        confirmacion = QMessageBox.question(
            self, "Confirmar eliminación",
            f"¿Eliminar al usuario '{usuario}'? Esta acción no se puede deshacer.",
        )
        if confirmacion != QMessageBox.Yes:
            return
        self._resultado(*self.gestor.eliminar_usuario(usuario, self.sesion.get("usuario")))


# --- Prueba aislada del módulo ---

def _probar_modulo():
    from PySide6.QtWidgets import QApplication, QMainWindow
    from core.db import init_db
    from core.theme import generar_qss

    init_db()
    app = QApplication(sys.argv)
    app.setStyleSheet(generar_qss())

    login = LoginWindow()
    ventanas = {}

    def abrir(sesion):
        ventana = QMainWindow()
        ventana.setWindowTitle(f"M3 — {sesion['usuario']} ({sesion['rol']})")
        ventana.setCentralWidget(TabUsuarios(sesion))
        ventana.resize(900, 600)
        ventana.show()
        ventanas["m3"] = ventana
        login.close()

    login.login_exitoso.connect(abrir)
    login.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    _probar_modulo()