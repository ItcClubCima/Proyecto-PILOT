"""
core/theme.py

Paleta de colores única del proyecto (interfaz oscura) y generador
del stylesheet QSS global para PyQt/PySide.

REGLA DEL PROYECTO: Ningún archivo de UI debe escribir un color en hexadecimal
directamente (ej. "#4FA3F7"). Todos importan COLORS desde aquí.
Si se definen colores institucionales oficiales, se cambian UNA VEZ
en este diccionario y se propagan automáticamente a toda la aplicación.
"""

COLORS = {
    "fondo_principal": "#1E1E2E",
    "fondo_panel": "#2A2A3C",
    "fondo_hover": "#333348",
    "texto_principal": "#E4E4E7",
    "texto_secundario": "#9A9AA5",
    "acento": "#4FA3F7",
    "acento_hover": "#6BB3F9",
    "exito": "#4CAF50",
    "exito_bg": "#1E3A29",
    "advertencia": "#FFB74D",
    "error": "#EF5350",
    "error_bg": "#3D2024",
    "borde": "#3A3A4C",
    "seleccion": "#3E4461",
}

RADIO_BORDE = "6px"
FUENTE = "Segoe UI"


def generar_qss() -> str:
    """Genera el stylesheet QSS global de la aplicación a partir de COLORS.
    Se aplica una sola vez sobre QApplication en main.py."""
    return f"""
    /* Estilos Generales Base */
    QWidget {{
        background-color: {COLORS['fondo_principal']};
        color: {COLORS['texto_principal']};
        font-family: '{FUENTE}', sans-serif;
        font-size: 10pt;
    }}

    /* Botones */
    QPushButton {{
        background-color: {COLORS['acento']};
        color: white;
        border: none;
        border-radius: {RADIO_BORDE};
        padding: 7px 18px;
        font-weight: bold;
    }}
    QPushButton:hover {{
        background-color: {COLORS['acento_hover']};
    }}
    QPushButton:pressed {{
        background-color: {COLORS['acento']};
    }}
    QPushButton:disabled {{
        background-color: {COLORS['borde']};
        color: {COLORS['texto_secundario']};
    }}
    QPushButton[secundario="true"] {{
        background-color: transparent;
        border: 1px solid {COLORS['borde']};
        color: {COLORS['texto_principal']};
        font-weight: normal;
    }}
    QPushButton[secundario="true"]:hover {{
        background-color: {COLORS['fondo_panel']};
        border-color: {COLORS['acento']};
    }}

    /* Entradas de Texto y Desplegables */
    QLineEdit, QComboBox, QDateEdit, QSpinBox, QTextEdit {{
        background-color: {COLORS['fondo_panel']};
        border: 1px solid {COLORS['borde']};
        border-radius: {RADIO_BORDE};
        padding: 6px 10px;
        color: {COLORS['texto_principal']};
    }}
    QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QSpinBox:focus {{
        border: 1px solid {COLORS['acento']};
    }}

    /* Tablas de Datos (Ej: Historial de Accesos, Lista de Usuarios) */
    QTableWidget {{
        background-color: {COLORS['fondo_panel']};
        gridline-color: {COLORS['borde']};
        border: 1px solid {COLORS['borde']};
        border-radius: {RADIO_BORDE};
        selection-background-color: {COLORS['seleccion']};
        selection-color: {COLORS['texto_principal']};
    }}
    QHeaderView::section {{
        background-color: {COLORS['fondo_principal']};
        color: {COLORS['texto_secundario']};
        padding: 8px;
        font-weight: bold;
        border: none;
        border-bottom: 2px solid {COLORS['borde']};
    }}
    QTableWidget QTableCornerButton::section {{
        background-color: {COLORS['fondo_principal']};
        border: none;
    }}

    /* Contenedores y Tarjetas */
    QFrame[tarjeta="true"] {{
        background-color: {COLORS['fondo_panel']};
        border: 1px solid {COLORS['borde']};
        border-radius: {RADIO_BORDE};
    }}

    /* Pestañas (QTabWidget) */
    QTabWidget::pane {{
        border: 1px solid {COLORS['borde']};
        border-radius: {RADIO_BORDE};
        background-color: {COLORS['fondo_panel']};
    }}
    QTabBar::tab {{
        background-color: {COLORS['fondo_principal']};
        color: {COLORS['texto_secundario']};
        padding: 8px 16px;
        border-top-left-radius: {RADIO_BORDE};
        border-top-right-radius: {RADIO_BORDE};
        margin-right: 2px;
    }}
    QTabBar::tab:selected {{
        background-color: {COLORS['fondo_panel']};
        color: {COLORS['acento']};
        font-weight: bold;
    }}
    QTabBar::tab:hover:!selected {{
        background-color: {COLORS['fondo_hover']};
    }}

    /* Etiquetas Especiales */
    QLabel[rol="titulo"] {{
        font-size: 14pt;
        font-weight: bold;
        color: {COLORS['texto_principal']};
    }}
    QLabel[rol="subtitulo"] {{
        font-size: 11pt;
        font-weight: bold;
        color: {COLORS['acento']};
    }}
    QLabel[rol="secundario"] {{
        color: {COLORS['texto_secundario']};
    }}

    /* Mensajes de Validación para Escáner RFID (M4 -> M2) */
    QLabel[estado="exito"] {{
        background-color: {COLORS['exito_bg']};
        color: {COLORS['exito']};
        border: 1px solid {COLORS['exito']};
        border-radius: {RADIO_BORDE};
        padding: 10px;
        font-weight: bold;
    }}
    QLabel[estado="error"] {{
        background-color: {COLORS['error_bg']};
        color: {COLORS['error']};
        border: 1px solid {COLORS['error']};
        border-radius: {RADIO_BORDE};
        padding: 10px;
        font-weight: bold;
    }}

    /* Barras de Desplazamiento (Scrollbar Oscuro) */
    QScrollBar:vertical {{
        border: none;
        background-color: {COLORS['fondo_principal']};
        width: 10px;
        margin: 0px;
    }}
    QScrollBar::handle:vertical {{
        background-color: {COLORS['borde']};
        min-height: 20px;
        border-radius: 5px;
    }}
    QScrollBar::handle:vertical:hover {{
        background-color: {COLORS['texto_secundario']};
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
    }}
    """