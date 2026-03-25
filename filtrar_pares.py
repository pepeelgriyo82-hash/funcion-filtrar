def filtrar_numeros_pares(lista_numeros):
    """
    Función que recibe una lista de números
    y devuelve una nueva lista con los números pares.
    """

    numeros_pares = []

    for numero in lista_numeros:
        if numero % 2 == 0:
            numeros_pares.append(numero)

    return numeros_pares


# =========================
# PROBRAR CON ALGUNOS DATOS
# =========================

numeros = [1, 2, 3, 4, 5, 6]

resultado = filtrar_numeros_pares(numeros)

print("Lista original:", numeros)
print("Números pares:", resultado)