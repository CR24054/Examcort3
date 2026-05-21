print("Bienvenido, para continuar necesitas ingresar los siguientes valores")

c = []

while len(c) < 3:
    nv = len(c) + 1
    v = input("Ingresa el valor " + str(nv) + ": ")
    try:
        val = float(v)
    except ValueError:
        print("Valor inválido, intenta de nuevo.")
        continue
    c.append(val)

n = len(c) - 1

print(n)