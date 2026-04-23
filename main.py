import sys
import os
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtGui import QIcon

from ventanas.gauss_jordan_ventana import GaussJordanWidget
from ventanas.interpolacion_ventana import InterpolacionWidget
from ventanas.determinante_ventana import DeterminanteWidget


UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gui", "menu_principal.ui")

ESTILO_BTN_ACTIVO = """
    background-color: #313244;
    color: #cdd6f4;
    border: none;
    border-left: 3px solid {color};
    border-radius: 0px;
    padding: 10px 14px;
    text-align: left;
    font-family: Segoe UI;
    font-size: 13px;
"""

ESTILO_BTN_INACTIVO = """
    background-color: transparent;
    color: #a6adc8;
    border: none;
    border-radius: 8px;
    padding: 10px 14px;
    text-align: left;
    font-family: Segoe UI;
    font-size: 13px;
"""

COLORES_MODULO = {
    "gauss":          "#89b4fa",
    "interpolacion":  "#f9e2af",
    "determinante":   "#a6e3a1"
}


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        uic.loadUi(UI_PATH, self)

        self.widget_gauss = GaussJordanWidget()
        self.widget_interpolacion = InterpolacionWidget()
        self.widget_determinante = DeterminanteWidget()

        self.stacked_widget.addWidget(self.widget_determinante)
        self.stacked_widget.addWidget(self.widget_gauss)
        self.stacked_widget.addWidget(self.widget_interpolacion)

        self.btn_gauss.clicked.connect(lambda: self.cambiar_modulo("gauss"))
        self.btn_interpolacion.clicked.connect(lambda: self.cambiar_modulo("interpolacion"))
        self.btn_determinante.clicked.connect(lambda: self.cambiar_modulo("determinante"))
        self.btn_cerrar.clicked.connect(self.close)

        self.cambiar_modulo("determinante")

    def cambiar_modulo(self, modulo):
        indices = {
            "determinante": 0,
            "gauss": 1,
            "interpolacion": 2
        }
        botones = {
            "gauss": self.btn_gauss,
            "interpolacion": self.btn_interpolacion,
            "determinante": self.btn_determinante
        }

        self.stacked_widget.setCurrentIndex(indices[modulo])

        for nombre, boton in botones.items():
            if nombre == modulo:
                boton.setStyleSheet(ESTILO_BTN_ACTIVO.format(color=COLORES_MODULO[modulo]))
            else:
                boton.setStyleSheet(ESTILO_BTN_INACTIVO)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    ventana = MainWindow()
    ventana.show()
    sys.exit(app.exec_())
