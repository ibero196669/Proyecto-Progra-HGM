import os
from PyQt5 import uic
from PyQt5.QtWidgets import QWidget
from logica.gauss_jordan import gauss_jordan


UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gui", "interfaz_gauss_jordan.ui")


class GaussJordanWidget(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        uic.loadUi(UI_PATH, self)

        self.radio_2x2.toggled.connect(self.cambiar_tamano)
        self.radio_3x3.toggled.connect(self.cambiar_tamano)
        self.btn_resolver.clicked.connect(self.ejecutar_gauss_jordan)
        self.btn_limpiar.clicked.connect(self.limpiar)

    def cambiar_tamano(self):
        es_3x3 = self.radio_3x3.isChecked()

        for widget in [self.a13, self.a23, self.a31, self.a32, self.a33, self.b3, self.lbl_enc_z]:
            widget.setVisible(es_3x3)

        self.limpiar()

    def leer_valor(self, campo):
        texto = campo.text().strip()
        if texto == "" or texto == "-":
            raise ValueError(f"Campo vacío o inválido.")
        return float(texto)

    def ejecutar_gauss_jordan(self):
        self.lbl_error.setText("")

        try:
            if self.radio_2x2.isChecked():
                coeficientes = [
                    [self.leer_valor(self.a11), self.leer_valor(self.a12)],
                    [self.leer_valor(self.a21), self.leer_valor(self.a22)]
                ]
                constantes = [self.leer_valor(self.b1), self.leer_valor(self.b2)]
            else:
                coeficientes = [
                    [self.leer_valor(self.a11), self.leer_valor(self.a12), self.leer_valor(self.a13)],
                    [self.leer_valor(self.a21), self.leer_valor(self.a22), self.leer_valor(self.a23)],
                    [self.leer_valor(self.a31), self.leer_valor(self.a32), self.leer_valor(self.a33)]
                ]
                constantes = [self.leer_valor(self.b1), self.leer_valor(self.b2), self.leer_valor(self.b3)]

            soluciones, pasos = gauss_jordan(coeficientes, constantes)

            resultado = "  ".join([f"{var} = {val}" for var, val in soluciones.items()])
            self.lbl_resultado.setText(f"✔  {resultado}")

        except Exception as e:
            self.lbl_error.setText(f"⚠ {str(e)}")
            self.lbl_resultado.setText("No se pudo resolver el sistema.")

    def limpiar(self):
        campos = [
            self.a11, self.a12, self.a13,
            self.a21, self.a22, self.a23,
            self.a31, self.a32, self.a33,
            self.b1, self.b2, self.b3
        ]
        for campo in campos:
            campo.clear()

        self.lbl_resultado.setText("El resultado aparecerá aquí...")
        self.lbl_error.setText("")
        self.a11.setFocus()
