a = 3
b = 4

resultado = 0
operacion = ""
x = 0

while x < b:
    resultado = resultado + a
    operacion = operacion + str(a)
    if x < b - 1:
        operacion = operacion + "+"
    x = x + 1

operacion = operacion + "=" + str(resultado)
print(operacion)
