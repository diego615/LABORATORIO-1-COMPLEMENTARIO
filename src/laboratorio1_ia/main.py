def suma(a: int, b: int) -> int:
    return a + b


def multiplicacion(a: int, b: int) -> int:
    return a * b


def es_mayor_que_cinco(valor: int) -> bool:
    return valor > 5


def main() -> None:
    print("Curso: Sistemas Inteligentes")
    print("Sesión 1 - Entorno reproducible con Poetry")
    
    a = 10
    b = 2

    resultado = suma(a, b)
    print("La suma es:", resultado)

    resultado_multi = multiplicacion(a, b)
    print("La multiplicación es:", resultado_multi)

    if es_mayor_que_cinco(resultado):
        print("La suma es mayor que 5")
    else:
        print("La suma es menor o igual que 5")

    numero = int(input("Ingrese un número entero por favor: "))
    print("El número que ingresaste es:", numero)


if __name__ == "__main__":
    main()