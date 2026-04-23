from fractions import Fraction


def crear_matriz_aumentada(coeficientes, constantes):
    n = len(coeficientes)
    matriz = []
    for i in range(n):
        fila = [Fraction(coeficientes[i][j]) for j in range(n)]
        fila.append(Fraction(constantes[i]))
        matriz.append(fila)
    return matriz


def copiar_matriz(matriz):
    return [fila[:] for fila in matriz]


def matriz_a_texto(matriz):
    filas = []
    for fila in matriz:
        valores = [str(float(v)) if v.denominator != 1 else str(int(v)) for v in fila]
        filas.append(valores)
    return filas


def gauss_jordan(coeficientes, constantes):
    n = len(coeficientes)
    matriz = crear_matriz_aumentada(coeficientes, constantes)
    pasos = []

    pasos.append({
        "descripcion": "Matriz aumentada inicial [A|b]",
        "matriz": matriz_a_texto(copiar_matriz(matriz))
    })

    for col in range(n):
        pivote_fila = None
        for fila in range(col, n):
            if matriz[fila][col] != 0:
                pivote_fila = fila
                break

        if pivote_fila is None:
            raise ValueError(f"El sistema no tiene solución única (columna {col + 1} sin pivote).")

        if pivote_fila != col:
            matriz[col], matriz[pivote_fila] = matriz[pivote_fila], matriz[col]
            pasos.append({
                "descripcion": f"Intercambiar fila {col + 1} con fila {pivote_fila + 1}",
                "matriz": matriz_a_texto(copiar_matriz(matriz))
            })

        pivote = matriz[col][col]
        if pivote != 1:
            factor = Fraction(1, pivote)
            matriz[col] = [elemento * factor for elemento in matriz[col]]
            pasos.append({
                "descripcion": f"F{col + 1} → F{col + 1} × (1/{pivote})",
                "matriz": matriz_a_texto(copiar_matriz(matriz))
            })

        for fila in range(n):
            if fila != col and matriz[fila][col] != 0:
                factor = matriz[fila][col]
                matriz[fila] = [
                    matriz[fila][j] - factor * matriz[col][j]
                    for j in range(n + 1)
                ]
                pasos.append({
                    "descripcion": f"F{fila + 1} → F{fila + 1} - ({factor}) × F{col + 1}",
                    "matriz": matriz_a_texto(copiar_matriz(matriz))
                })

    soluciones = {}
    variables = ["x", "y", "z"]
    for i in range(n):
        valor = matriz[i][n]
        soluciones[variables[i]] = float(valor) if valor.denominator != 1 else int(valor)

    pasos.append({
        "descripcion": "Matriz identidad — solución encontrada",
        "matriz": matriz_a_texto(copiar_matriz(matriz))
    })

    return soluciones, pasos
