def construir_tabla(x, y):
    n = len(x)
    tabla = [[0.0] * n for _ in range(n)]

    for i in range(n):
        tabla[i][0] = y[i]

    for j in range(1, n):
        for i in range(n - j):
            tabla[i][j] = (tabla[i + 1][j - 1] - tabla[i][j - 1]) / (x[i + j] - x[i])

    return tabla


def obtener_coeficientes(tabla):
    return [tabla[0][j] for j in range(len(tabla))]


def evaluar_polinomio(x_puntos, coeficientes, x_val):
    n = len(coeficientes)
    resultado = coeficientes[0]
    producto = 1.0

    for i in range(1, n):
        producto *= (x_val - x_puntos[i - 1])
        resultado += coeficientes[i] * producto

    return resultado


def construir_expresion_polinomio(x_puntos, coeficientes):
    n = len(coeficientes)
    terminos = []

    def formatear_numero(val):
        if val == int(val):
            return str(int(val))
        return f"{val:.4f}"

    terminos.append(formatear_numero(coeficientes[0]))

    for i in range(1, n):
        coef = coeficientes[i]
        if coef == 0:
            continue

        termino = ""
        for j in range(i):
            xj = x_puntos[j]
            if xj == 0:
                termino += f"(x)"
            elif xj > 0:
                termino += f"(x - {formatear_numero(xj)})"
            else:
                termino += f"(x + {formatear_numero(abs(xj))})"

        if coef >= 0:
            terminos.append(f"+ {formatear_numero(coef)}{termino}")
        else:
            terminos.append(f"- {formatear_numero(abs(coef))}{termino}")

    return "P(x) = " + " ".join(terminos)


def generar_puntos_grafica(x_puntos, coeficientes, num_puntos=200):
    x_min = min(x_puntos) - 1
    x_max = max(x_puntos) + 1
    paso = (x_max - x_min) / num_puntos

    puntos_x = [x_min + i * paso for i in range(num_puntos + 1)]
    puntos_y = [evaluar_polinomio(x_puntos, coeficientes, xv) for xv in puntos_x]

    return puntos_x, puntos_y


def tabla_a_texto(x, tabla):
    n = len(x)
    filas = []

    encabezado = ["x", "f[x]"] + [f"f[x]{i}" for i in range(1, n)]
    filas.append(encabezado)

    for i in range(n):
        fila = [str(x[i])]
        for j in range(n - i):
            val = tabla[i][j]
            if val == int(val):
                fila.append(str(int(val)))
            else:
                fila.append(f"{val:.4f}")
        filas.append(fila)

    return filas


def interpolacion_newton(x, y):
    if len(x) != len(y):
        raise ValueError("Los vectores x e y deben tener el mismo tamaño.")
    if len(set(x)) != len(x):
        raise ValueError("Los valores de x no deben repetirse.")
    if len(x) < 2:
        raise ValueError("Se necesitan al menos 2 puntos.")

    tabla = construir_tabla(x, y)
    coeficientes = obtener_coeficientes(tabla)
    expresion = construir_expresion_polinomio(x, coeficientes)
    tabla_texto = tabla_a_texto(x, tabla)
    puntos_x, puntos_y = generar_puntos_grafica(x, coeficientes)

    pasos = []
    pasos.append(("Puntos ingresados", list(zip(x, y))))
    pasos.append(("Tabla de diferencias divididas", tabla_texto))
    pasos.append(("Coeficientes del polinomio", [round(c, 4) for c in coeficientes]))
    pasos.append(("Polinomio de Newton", expresion))

    return coeficientes, expresion, tabla_texto, puntos_x, puntos_y, pasos
