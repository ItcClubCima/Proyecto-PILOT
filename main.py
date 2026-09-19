"""
main.py

Punto de entrada del proyecto. Inicializa la base de datos, pide login
(M3) y abre la ventana principal con la sesión iniciada
"""

import sys
from PySide6.QtWidgets import QApplication

from core.db import init_db
from core.theme import generar_qss
from ui.APP.main_window import MainWindow
from ui.m3_seguridad.m3_seguridad import LoginWindow


def main():
    init_db()

    app = QApplication(sys.argv)
    app.setStyleSheet(generar_qss())

    login = LoginWindow()
    ventanas = {}

    def abrir_principal(sesion):
        ventanas["principal"] = MainWindow(sesion)
        ventanas["principal"].show()
        login.close()

    login.login_exitoso.connect(abrir_principal)
    login.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()