print("Bienvenido, para continuar necesitas ingresar los siguientes valores")

c = []

while len(c) < 4:
    nv = len(c) + 1
    v = input("Ingresa el valor " + str(nv) + ": ")
    try:
        val = float(v)
    except ValueError:
        print("Valor inválido, intenta de nuevo.")
        continue
    c.append(val)

n = len(c) - 1

x_val_str = input("Ingresa el valor de x: ")
try:
    x_val = float(x_val_str)
except ValueError:
    print("Valor de x inválido, usando 0.")
    x_val = 0.0

def hornerRecursiva(d, ini, fin, x_val):
    if ini == fin:
        return d[fin]
    else:
        return d[ini] + x_val * hornerRecursiva(d, ini+1, fin, x_val)

resultado = hornerRecursiva(c[::-1], 0, n, x_val)

print("Resultado:", resultado)





