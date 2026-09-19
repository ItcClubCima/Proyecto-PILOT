"""
main.py

Punto de entrada del proyecto. Inicializa la base de datos y abre
directamente la ventana principal
"""

import sys
from PySide6.QtWidgets import QApplication

from core.db import init_db
from core.theme import generar_qss
from ui.APP.main_window import MainWindow


def main():
    init_db()

    app = QApplication(sys.argv)
    app.setStyleSheet(generar_qss())

    ventana = MainWindow()
    ventana.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()