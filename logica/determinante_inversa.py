def determinante_2x2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def determinante_3x3(m):
    d1 = m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
    d2 = m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
    d3 = m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    return d1 - d2 + d3


def inversa_2x2(m, det):
    factor = 1 / det
    inversa = [
        [ m[1][1] * factor, -m[0][1] * factor],
        [-m[1][0] * factor,  m[0][0] * factor]
    ]
    return inversa


def cofactor(m, fila, col):
    menor = [
        [m[i][j] for j in range(3) if j != col]
        for i in range(3) if i != fila
    ]
    signo = (-1) ** (fila + col)
    return signo * determinante_2x2(menor)


def matriz_adjunta(m):
    cofactores = [[cofactor(m, i, j) for j in range(3)] for i in range(3)]
    adjunta = [[cofactores[j][i] for j in range(3)] for i in range(3)]
    return adjunta, cofactores


def inversa_3x3(m, det):
    adjunta, cofactores = matriz_adjunta(m)
    inversa = [[adjunta[i][j] / det for j in range(3)] for i in range(3)]
    return inversa, adjunta, cofactores


def formatear_numero(val):
    if isinstance(val, float) and val == int(val):
        return str(int(val))
    if isinstance(val, float):
        return f"{val:.4f}".rstrip("0").rstrip(".")
    return str(val)


def formatear_matriz(m):
    return [[formatear_numero(v) for v in fila] for fila in m]


def calcular_2x2(m):
    a, b = m[0][0], m[0][1]
    c, d = m[1][0], m[1][1]
    det = determinante_2x2(m)

    pasos = []
    pasos.append(("Fórmula del determinante 2×2", "det(A) = ad - bc"))
    pasos.append(("Sustitución", f"det(A) = ({a})({d}) - ({b})({c})"))
    pasos.append(("Resultado", f"det(A) = {a*d} - {b*c} = {det}"))

    if det == 0:
        pasos.append(("Inversa", "La matriz no tiene inversa porque det(A) = 0"))
        return det, None, pasos

    inv = inversa_2x2(m, det)
    pasos.append(("Fórmula de la inversa 2×2", "A⁻¹ = (1/det) × [ d  -b / -c   a ]"))
    pasos.append(("Factor escalar", f"1/det = 1/{formatear_numero(det)} = {formatear_numero(1/det)}"))
    pasos.append(("Matriz inversa", formatear_matriz(inv)))

    return det, inv, pasos


def calcular_3x3(m):
    pasos = []

    pasos.append(("Método", "Regla de Sarrus para el determinante 3×3"))
    pasos.append(("Diagonal principal (+)",
        f"(+) {m[0][0]}×{m[1][1]}×{m[2][2]} + {m[0][1]}×{m[1][2]}×{m[2][0]} + {m[0][2]}×{m[1][0]}×{m[2][1]}"))
    pasos.append(("Diagonal secundaria (−)",
        f"(−) {m[2][0]}×{m[1][1]}×{m[0][2]} + {m[2][1]}×{m[1][2]}×{m[0][0]} + {m[2][2]}×{m[1][0]}×{m[0][1]}"))

    d1 = m[0][0] * m[1][1] * m[2][2]
    d2 = m[0][1] * m[1][2] * m[2][0]
    d3 = m[0][2] * m[1][0] * m[2][1]
    d4 = m[2][0] * m[1][1] * m[0][2]
    d5 = m[2][1] * m[1][2] * m[0][0]
    d6 = m[2][2] * m[1][0] * m[0][1]

    det = determinante_3x3(m)
    pasos.append(("Cálculo", f"det(A) = ({d1} + {d2} + {d3}) - ({d4} + {d5} + {d6})"))
    pasos.append(("Resultado", f"det(A) = {d1+d2+d3} - {d4+d5+d6} = {det}"))

    if det == 0:
        pasos.append(("Inversa", "La matriz no tiene inversa porque det(A) = 0"))
        return det, None, pasos

    inv, adjunta, cofactores = inversa_3x3(m, det)

    pasos.append(("Método inversa", "A⁻¹ = (1/det) × Adj(A)"))
    pasos.append(("Matriz de cofactores", formatear_matriz(cofactores)))
    pasos.append(("Matriz adjunta (transpuesta de cofactores)", formatear_matriz(adjunta)))
    pasos.append(("Matriz inversa A⁻¹", formatear_matriz(inv)))

    return det, inv, pasos


def calcular(matriz, tamano):
    if tamano == "2x2":
        return calcular_2x2(matriz)
    return calcular_3x3(matriz)
