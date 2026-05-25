import csv
import matplotlib.pyplot as plt
import numpy as np

def obtener_polinomio_lineal(x0, y0, x1, y1):
    # arma el texto de la ecuacion lineal 
    if x1 == x0:
        raise ValueError("x0 y x1 no pueden ser iguales")
    m = (y1 - y0) / (x1 - x0)
    b = y0 - m * x0
    signo = "+" if b >= 0 else "-"
    return f"p_1(x) = {m:.4f}x {signo} {abs(b):.4f}"

def obtener_polinomio_lagrange(x_list, y_list):
    # arma la formula en texto para el polinomio de lagrange
    if len(x_list) != len(y_list):
        raise ValueError("las listas x e y deben tener el mismo tamaño")
    n = len(x_list)
    terminos_polinomio = []
    for i in range(n):
        numerador = []
        denominador = 1.0
        for j in range(n):
            if i != j:
                numerador.append(f"(x - {x_list[j]})")
                denominador *= (x_list[i] - x_list[j])
        str_numerador = " * ".join(numerador)
        coeficiente = y_list[i] / denominador
        if coeficiente != 0:
            signo = "+" if coeficiente > 0 else "-"
            if not terminos_polinomio and coeficiente > 0:
                signo = ""
            if n > 1:
                terminos_polinomio.append(f"{signo} {abs(coeficiente):.4f} * {str_numerador}".strip())
            else:
                terminos_polinomio.append(f"{signo} {abs(coeficiente):.4f}".strip())
    return " ".join(terminos_polinomio)

def predecir_y(a0, a1, x_val):
    # calcula y predice un punto en la regresion lineal
    return a1 * x_val + a0

def evaluar_polinomio_muller(coe, x):
    # sirve para evaluar f(x) y mandarlo al metodo de muller
    resultado = coe[0]
    for i in range(1, len(coe)):
        resultado = resultado * x + coe[i]
    return resultado

def exportar_csv(nombre_archivo, encabezados, filas):
    # guarda los datos en un csv
    try:
        if not nombre_archivo.endswith('.csv'):
            nombre_archivo += '.csv'
            
        with open(nombre_archivo, mode='w', newline='', encoding='utf-8-sig') as archivo_csv:
            escritor = csv.writer(archivo_csv, delimiter=';')
            escritor.writerow(encabezados)
            for fila in filas:
                escritor.writerow(fila)
        print(f"\ndatos exportados exitosamente a {nombre_archivo}")
    except Exception as e:
        print(f"\nerror al intentar exportar el archivo csv: {e}")

def graficar_lineal(x0, y0, x1, y1, x_val, y_val):
    # dibuja la grafica lineal
    plt.plot([x0, x1], [y0, y1], 'bo-', label='datos')
    plt.plot(x_val, y_val, 'ro', label='interpolacion')
    plt.legend()
    plt.grid(True)
    plt.show()

def graficar_lagrange(x_list, y_list, x_val, y_val, func_eval):
    x_min = min(x_list + [x_val])
    x_max = max(x_list + [x_val])
    margen = (x_max - x_min) * 0.1
    if margen == 0:
        margen = 1
    xs = np.linspace(x_min - margen, x_max + margen, 100)
    ys = [func_eval(x_list, y_list, x)[0] for x in xs]
    plt.plot(xs, ys, 'b-', label='polinomio lagrange')
    plt.plot(x_list, y_list, 'ko', label='datos')
    plt.plot(x_val, y_val, 'ro', label='interpolacion')
    plt.legend()
    plt.grid(True)
    plt.show()

def graficar_minimos_cuadrados(x_list, y_list, a0, a1, x_val, y_val):
    x_min = min(x_list + [x_val])
    x_max = max(x_list + [x_val])
    margen = (x_max - x_min) * 0.1
    if margen == 0:
        margen = 1
    xs = np.linspace(x_min - margen, x_max + margen, 100)
    ys = a1 * xs + a0
    plt.plot(x_list, y_list, 'ko', label='datos')
    plt.plot(xs, ys, 'b-', label='recta regresion')
    plt.plot(x_val, y_val, 'ro', label='prediccion')
    plt.legend()
    plt.grid(True)
    plt.show()

def graficar_horner(coeficientes, x_val, y_val, func_eval):
    margen = abs(x_val) * 0.5 if x_val != 0 else 5
    xs = np.linspace(x_val - margen, x_val + margen, 100)
    ys = [func_eval(coeficientes, x)[0] for x in xs]
    plt.plot(xs, ys, 'b-', label='polinomio')
    plt.plot(x_val, y_val, 'ro', label='evaluacion')
    plt.legend()
    plt.grid(True)
    plt.show()

def graficar_muller(coe, func_eval, raiz):
    if isinstance(raiz, complex):
        print("\nla raiz es compleja, no se graficara en el plano real.")
        return
    margen = abs(raiz) * 0.5 if raiz != 0 else 5
    xs = np.linspace(raiz - margen, raiz + margen, 100)
    ys = [func_eval(coe, x) for x in xs]
    plt.plot(xs, ys, 'b-', label='funcion')
    plt.plot(raiz, 0, 'ro', label='raiz')
    plt.axhline(0, color='black', linewidth=1)
    plt.legend()
    plt.grid(True)
    plt.show()
