opcion = 0

while opcion != 5:
    print("1 Suma")
    print("2 Resta")
    print("3 Multiplicar")
    print("4 Dividir")
    print("5 Salir")

    opcion = int(input("Opcion: "))

    a = int(input("a: "))
    b = int(input("b: "))

    if opcion == 1:
        print(a + b)

    if opcion == 2:
        print(a - b)

    if opcion == 3:
        r = 0
        x = 0
        while x < b:
            r = r + a
            x = x + 1
        print(r)

    if opcion == 4:
        print(a / b)

    if opcion == 5:
        print("bye bye")
