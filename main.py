from methods import (
    interpolacion_lineal, 
    interpolacion_lagrange, 
    regresion_lineal_minimos_cuadrados, 
    metodo_horner, 
    metodo_muller
)
from utils import (
    obtener_polinomio_lineal, 
    obtener_polinomio_lagrange, 
    predecir_y, 
    evaluar_polinomio_muller, 
    exportar_csv,
    graficar_lineal,
    graficar_lagrange,
    graficar_minimos_cuadrados,
    graficar_horner,
    graficar_muller
)

def menu():
    print("\n" + "="*45)
    print("metodos numericos") 
    print("="*45)
    print("1. interpolacion lineal")
    print("2. interpolacion de lagrange")
    print("3. regresion lineal por minimos cuadrados")
    print("4. metodo de horner")
    print("5. metodo de muller")
    print("6. salir")
    print("="*45)
    
def preguntar_csv(encabezados, filas, nombre_defecto):
    opcion = input("\ndesea exportar los resultados a formato csv? (s/n): ").strip().lower()
    if opcion == 's':
        nombre = input(f"ingrese el nombre del archivo (presione enter para usar '{nombre_defecto}'): ").strip()
        if not nombre:
            nombre = nombre_defecto
        exportar_csv(nombre, encabezados, filas)

def preguntar_grafica(funcion_graficadora, *args):
    opcion = input("\ndesea ver la grafica? (s/n): ").strip().lower()
    if opcion == 's':
        try:
            funcion_graficadora(*args)
        except Exception as e:
            print(f"\nerror al generar la grafica: {e}")

def main():
    while True:
        menu()
        opcion = input("seleccione una opcion: ").strip()
        
        if opcion == '1':
            print("\n--- interpolacion lineal ---")
            try:
                entrada = input("ingrese x0, y0, x1, y1 separados por coma: ")
                datos = [float(val.strip()) for val in entrada.split(",")]
                if len(datos) != 4:
                    raise ValueError("debe ingresar exactamente 4 valores.")
                x0, y0, x1, y1 = datos
                
                polinomio = obtener_polinomio_lineal(x0, y0, x1, y1)
                print(f"\npolinomio calculado: {polinomio}")
                
                x_val = float(input("\ningrese el valor de x a interpolar: "))
                resultado, iteraciones = interpolacion_lineal(x0, y0, x1, y1, x_val)
                print(f"el valor interpolado en x = {x_val} es y = {resultado:.6f}")
                print(f"iteraciones calculadas: {iteraciones}")
                
                preguntar_csv(["metodo", "datos x", "datos y", "polinomio", "x evaluado", "resultado", "iteraciones"], 
                              [["interpolacion lineal", f"[{x0}, {x1}]", f"[{y0}, {y1}]", polinomio, x_val, resultado, iteraciones]], 
                              "interpolacion_lineal")
                preguntar_grafica(graficar_lineal, x0, y0, x1, y1, x_val, resultado)
                
            except ValueError as e:
                print(f"\nerror: {e}")
                
        elif opcion == '2':
            print("\n--- interpolacion de lagrange ---")
            try:
                entrada_x = input("ingrese los valores de x separados por coma: ")
                entrada_y = input("ingrese los valores de y separados por coma: ")
                
                x_list = [float(val.strip()) for val in entrada_x.split(",")]
                y_list = [float(val.strip()) for val in entrada_y.split(",")]
                
                polinomio = obtener_polinomio_lagrange(x_list, y_list)
                print(f"\npolinomio calculado: \np(x) = {polinomio}")
                
                x_val = float(input("\ningrese el valor de x a interpolar: "))
                resultado, iteraciones = interpolacion_lagrange(x_list, y_list, x_val)
                print(f"el valor interpolado en x = {x_val} es y = {resultado:.6f}")
                print(f"iteraciones calculadas: {iteraciones}")
                
                preguntar_csv(["metodo", "datos x", "datos y", "polinomio", "x evaluado", "resultado", "iteraciones"], 
                              [["interpolacion lagrange", str(x_list), str(y_list), polinomio, x_val, resultado, iteraciones]], 
                              "interpolacion_lagrange")
                preguntar_grafica(graficar_lagrange, x_list, y_list, x_val, resultado, interpolacion_lagrange)
                
            except ValueError as e:
                print(f"\nerror: {e}")
                
        elif opcion == '3':
            print("\n--- regresion lineal por minimos cuadrados ---")
            try:
                entrada_x = input("ingrese los valores de x separados por coma: ")
                entrada_y = input("ingrese los valores de y separados por coma: ")
                
                x_list = [float(val.strip()) for val in entrada_x.split(",")]
                y_list = [float(val.strip()) for val in entrada_y.split(",")]
                
                a0, a1, iteraciones = regresion_lineal_minimos_cuadrados(x_list, y_list)
                signo = "+" if a0 >= 0 else "-"
                print(f"\necuacion de la recta: y = {a1:.4f}x {signo} {abs(a0):.4f}")
                
                x_val = float(input("\ningrese el valor de x a predecir: "))
                resultado = predecir_y(a0, a1, x_val)
                print(f"el valor predecido en x = {x_val} es y = {resultado:.6f}")
                print(f"iteraciones calculadas: {iteraciones}")
                
                preguntar_csv(["metodo", "datos x", "datos y", "ecuacion recta", "a1 (pendiente)", "a0 (intercepto)", "x predecido", "resultado", "iteraciones"], 
                              [["minimos cuadrados", str(x_list), str(y_list), f"y = {a1:.4f}x {signo} {abs(a0):.4f}", a1, a0, x_val, resultado, iteraciones]], 
                              "minimos_cuadrados")
                preguntar_grafica(graficar_minimos_cuadrados, x_list, y_list, a0, a1, x_val, resultado)
                
            except ValueError as e:
                print(f"\nerror: {e}")
                
        elif opcion == '4':
            print("\n--- metodo de horner ---")
            try:
                entrada_coe = input("ingrese los coeficientes del polinomio separados por coma: ")
                coeficientes = [float(c.strip()) for c in entrada_coe.split(",")]
                
                x_val = float(input("ingrese el valor de x a evaluar: "))
                
                resultado, pasos = metodo_horner(coeficientes, x_val)
                print(f"\nresultado evaluado en x = {x_val}: {resultado}")
                print("\npasos de la recursion:")
                for paso in pasos:
                    print(paso)
                
                filas_export = [
                    ["metodo horner", str(coeficientes), x_val, resultado, len(pasos)],
                    [],
                    ["detalle de iteraciones / pasos:"]
                ]
                for paso in pasos:
                    filas_export.append([paso])
                
                preguntar_csv(["metodo", "coeficientes", "x evaluado", "resultado", "total de pasos"], 
                              filas_export, 
                              "metodo_horner")
                preguntar_grafica(graficar_horner, coeficientes, x_val, resultado, metodo_horner)
                
            except ValueError as e:
                print(f"\nerror: {e}")
                
        elif opcion == '5':
            print("\n--- metodo de muller ---")
            try:
                entrada_coe = input("ingrese los coeficientes del polinomio separados por coma: ")
                coe = [float(c.strip()) for c in entrada_coe.split(",")]
                
                def f_local(x):
                    return evaluar_polinomio_muller(coe, x)
                
                entrada_puntos = input("ingrese x0, x1, x2 separados por coma: ")
                x0, x1, x2 = [float(val.strip()) for val in entrada_puntos.split(",")]
                
                resultados, raiz, iteraciones = metodo_muller(f_local, x0, x1, x2)
                
                print("\niteraciones:")
                filas_csv = []
                for i, r, error in resultados:
                    print(f"iteracion {i}: x = {r}, error = {error}")
                    filas_csv.append([i, r, error])
                    
                if raiz is not None:
                    print(f"\nraiz final encontrada: {raiz}")
                    encabezados = ["metodo", "coeficientes", "puntos iniciales", "raiz final", "iteraciones totales"]
                    filas_export = [
                        ["metodo muller", str(coe), f"[{x0}, {x1}, {x2}]", raiz, iteraciones],
                        [],
                        ["iteracion", "x", "error"]
                    ] + filas_csv
                    preguntar_csv(encabezados, filas_export, "metodo_muller")
                    preguntar_grafica(graficar_muller, coe, f_local, raiz)
                else:
                    print("\nno se pudo encontrar la raiz con la tolerancia dada.")
                print(f"iteraciones totales: {iteraciones}")
                
            except ValueError as e:
                print(f"\nerror: {e}")
                
        elif opcion == '6':
            print("\nadios")
            break
        else:
            print("\nopcion no valida. por favor, intente de nuevo.")

if __name__ == "__main__":
    main()
