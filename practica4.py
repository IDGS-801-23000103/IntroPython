lista = []
repetidos = []
pares = []
impares = []
x = 0
while x < 20:
    # Se pide numero
    n = int(input("Numero: "))
    if n in lista:
        # guarda como repetido si ya existe el numerito
        repetidos.append(n)
    else:
        lista.append(n)
    # Aumenta el contador
    x = x + 1
lista.sort()
i = 0
while i < len(lista):
    # Si el numero es par
    if lista[i] % 2 == 0:
        pares.append(lista[i])
    else:
        impares.append(lista[i])
    # avanza
    i = i + 1
print("Lista ordenada:", lista)
print("Pares:", pares)
print("Impares:", impares)
print("Cantidad de repetidos:", len(repetidos))


