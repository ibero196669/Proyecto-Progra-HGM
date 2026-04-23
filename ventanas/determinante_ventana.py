import os
from PyQt5 import uic
from PyQt5.QtWidgets import QWidget
from logica.determinante_inversa import calcular


UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gui", "interfaz_determinante.ui")


class DeterminanteWidget(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        uic.loadUi(UI_PATH, self)

        self.radio_2x2.toggled.connect(self.cambiar_tamano)
        self.radio_3x3.toggled.connect(self.cambiar_tamano)
        self.btn_calcular.clicked.connect(self.ejecutar_calculo)
        self.btn_limpiar.clicked.connect(self.limpiar)

        self.campos_3x3 = [
            self.m13, self.m23,
            self.m31, self.m32, self.m33,
            self.lbl_enc_col3
        ]

    def cambiar_tamano(self):
        es_3x3 = self.radio_3x3.isChecked()
        for widget in self.campos_3x3:
            widget.setVisible(es_3x3)
        self.limpiar()

    def leer_valor(self, campo):
        texto = campo.text().strip()
        if not texto:
            raise ValueError("Hay campos vacíos en la matriz.")
        return float(texto)

    def leer_matriz(self):
        if self.radio_2x2.isChecked():
            return [
                [self.leer_valor(self.m11), self.leer_valor(self.m12)],
                [self.leer_valor(self.m21), self.leer_valor(self.m22)]
            ], "2x2"
        else:
            return [
                [self.leer_valor(self.m11), self.leer_valor(self.m12), self.leer_valor(self.m13)],
                [self.leer_valor(self.m21), self.leer_valor(self.m22), self.leer_valor(self.m23)],
                [self.leer_valor(self.m31), self.leer_valor(self.m32), self.leer_valor(self.m33)]
            ], "3x3"

    def ejecutar_calculo(self):
        self.lbl_error.setText("")

        try:
            matriz, tamano = self.leer_matriz()
            det, inv, pasos = calcular(matriz, tamano)

            if det == int(det):
                self.lbl_det_resultado.setText(f"✔  det(A) = {int(det)}")
            else:
                self.lbl_det_resultado.setText(f"✔  det(A) = {round(det, 6)}")

        except Exception as e:
            self.lbl_error.setText(f"⚠ {str(e)}")
            self.lbl_det_resultado.setText("No se pudo calcular.")

    def limpiar(self):
        for campo in [self.m11, self.m12, self.m13,
                      self.m21, self.m22, self.m23,
                      self.m31, self.m32, self.m33]:
            campo.clear()

        self.lbl_det_resultado.setText("El determinante aparecerá aquí...")
        self.lbl_error.setText("")
        self.m11.setFocus()
