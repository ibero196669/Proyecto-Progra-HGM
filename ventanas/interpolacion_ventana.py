import os
from PyQt5 import uic
from PyQt5.QtWidgets import QWidget
from logica.interpolacion import interpolacion_newton, evaluar_polinomio


UI_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gui", "interfaz_interpolacion.ui")


class InterpolacionWidget(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        uic.loadUi(UI_PATH, self)

        self.coeficientes_actuales = None
        self.x_puntos_actuales = None

        self.spin_puntos.valueChanged.connect(self.cambiar_puntos)
        self.btn_interpolar.clicked.connect(self.ejecutar_interpolacion)
        self.btn_evaluar.clicked.connect(self.ejecutar_evaluacion)
        self.btn_limpiar.clicked.connect(self.limpiar)
        self.input_evaluar.returnPressed.connect(self.ejecutar_evaluacion)

        self.filas_extras = {
            4: [self.lbl_p4, self.x4, self.y4],
            5: [self.lbl_p5, self.x5, self.y5]
        }

    def cambiar_puntos(self, valor):
        self.lbl_p3.setVisible(valor >= 3)
        self.x3.setVisible(valor >= 3)
        self.y3.setVisible(valor >= 3)

        for num, widgets in self.filas_extras.items():
            visible = valor >= num
            for w in widgets:
                w.setVisible(visible)

        self.limpiar()

    def leer_puntos(self):
        n = self.spin_puntos.value()
        campos_x = [self.x1, self.x2, self.x3, self.x4, self.x5]
        campos_y = [self.y1, self.y2, self.y3, self.y4, self.y5]

        x_vals = []
        y_vals = []

        for i in range(n):
            tx = campos_x[i].text().strip()
            ty = campos_y[i].text().strip()
            if not tx or not ty:
                raise ValueError(f"El punto P{i + 1} tiene campos vacíos.")
            x_vals.append(float(tx))
            y_vals.append(float(ty))

        return x_vals, y_vals

    def ejecutar_interpolacion(self):
        self.lbl_error.setText("")

        try:
            x_vals, y_vals = self.leer_puntos()
            coef, expr, tabla_texto, px, py, pasos = interpolacion_newton(x_vals, y_vals)

            self.coeficientes_actuales = coef
            self.x_puntos_actuales = x_vals

            self.lbl_polinomio.setText(expr)

        except ValueError as e:
            self.lbl_error.setText(f"⚠ {str(e)}")
            self.lbl_polinomio.setText("P(x) aparecerá aquí...")

    def ejecutar_evaluacion(self):
        if self.coeficientes_actuales is None:
            self.lbl_error.setText("⚠ Primero realiza la interpolación.")
            return

        texto = self.input_evaluar.text().strip()
        if not texto:
            self.lbl_error.setText("⚠ Ingresa un valor para evaluar.")
            return

        try:
            x_val = float(texto)
            resultado = evaluar_polinomio(self.x_puntos_actuales, self.coeficientes_actuales, x_val)
            self.lbl_evaluacion.setText(f"P({x_val}) = {round(resultado, 6)}")
            self.lbl_error.setText("")
        except ValueError:
            self.lbl_error.setText("⚠ Ingresa un número válido.")

    def limpiar(self):
        for campo in [self.x1, self.y1, self.x2, self.y2, self.x3, self.y3,
                      self.x4, self.y4, self.x5, self.y5, self.input_evaluar]:
            campo.clear()

        self.lbl_polinomio.setText("P(x) aparecerá aquí...")
        self.lbl_evaluacion.setText("P(x) = ?")
        self.lbl_error.setText("")
        self.coeficientes_actuales = None
        self.x_puntos_actuales = None
        self.x1.setFocus()
