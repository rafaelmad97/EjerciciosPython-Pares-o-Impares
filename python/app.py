def es_par(numero):
    """
    Función que determina si el número ingresado es par o impar
    Parámetros:
    numero (int): El número a evaluar
    Retorna:
    bool: True si el número es par, False si es impar
    """
    if numero % 2 == 0:
        return True
    else:
        return False


if __name__ == "__main__":
    numero = int(input("Ingrese un número entero: "))
    if es_par(numero):
        print(f"El número {numero} es par.")
    else:
        print(f"El número {numero} es impar.")
