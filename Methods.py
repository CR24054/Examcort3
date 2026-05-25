import cmath

def interpolacion_lineal(x0, y0, x1, y1, x_val):
    # hace la interpolacion lineal usando la formula directa
    # retorna el resultado y 1 iteracion
    if x1 == x0:
        raise ValueError("x0 y x1 no pueden ser iguales")
    y_val = y0 + ((y1 - y0) / (x1 - x0)) * (x_val - x0)
    return y_val, 1

def interpolacion_lagrange(x_list, y_list, x_val):
    # evalua el polinomio de lagrange en un punto x
    # retorna el resultado y 1 iteracion
    if len(x_list) != len(y_list):
        raise ValueError("las listas x e y deben tener el mismo tamaño")
    n = len(x_list)
    resultado = 0.0
    for i in range(n):
        termino = y_list[i]
        for j in range(n):
            if i != j:
                if x_list[i] == x_list[j]:
                    raise ValueError("los valores de x deben ser distintos")
                termino = termino * (x_val - x_list[j]) / (x_list[i] - x_list[j])
        resultado += termino
    return resultado, 1

def regresion_lineal_minimos_cuadrados(x_list, y_list):
    # hace los calculos para regresion lineal por minimos cuadrados
    # devuelve a0, a1 y 1 iteracion
    n = len(x_list)
    if n != len(y_list):
        raise ValueError("las listas x e y deben tener el mismo tamaño")
    if n < 2:
        raise ValueError("se requieren al menos 2 puntos para la regresion lineal")
    
    sum_x = sum(x_list)
    sum_y = sum(y_list)
    sum_xy = sum(x_list[i] * y_list[i] for i in range(n))
    sum_x2 = sum(x_list[i] ** 2 for i in range(n))
    
    denominador = (n * sum_x2) - (sum_x ** 2)
    if denominador == 0:
        raise ValueError("todos los puntos de x son iguales, no se puede calcular")
        
    a1 = (n * sum_xy - sum_x * sum_y) / denominador
    a0 = (sum_y - a1 * sum_x) / n
    return a0, a1, 1

def hornerRecursiva(d, ini, fin, x_val, pasos):
    # recursividad para resolver el metodo de horner
    # guarda cada paso en un arreglo
    if ini == fin:
        pasos.append(f"paso n={fin}: coeficiente inicial = {d[fin]}, acumulado = {d[fin]}")
        return d[fin]
    else:
        prev = hornerRecursiva(d, ini+1, fin, x_val, pasos)
        actual = d[ini] + x_val * prev
        pasos.append(f"paso n={ini}: {d[ini]} + ({x_val}) * ({prev}) = {actual}")
        return actual

def metodo_horner(coeficientes, x_val):
    # metodo principal de horner que llama a la recursion
    # devuelve la respuesta y la lista de iteraciones
    n = len(coeficientes) - 1
    pasos = []
    resultado = hornerRecursiva(coeficientes[::-1], 0, n, x_val, pasos)
    return resultado, pasos

def metodo_muller(f, x0, x1, x2, tol=1e-6, mx_ite=100000):
    # metodo de muller para encontrar raices
    # devuelve los pasos, la raiz final y el total de iteraciones
    resultados = []
    raiz_final = None
    for i in range(1, mx_ite + 1):
        h0 = x1 - x0
        h1 = x2 - x1 

        fx0 = f(x0)
        fx1 = f(x1)
        fx2 = f(x2)

        d0 = (fx1 - fx0)/h0 if h0 != 0 else 0
        d1 = (fx2 - fx1)/h1 if h1 != 0 else 0

        a = (d1 - d0)/(h1+h0) if (h1+h0) != 0 else 0
        b = (a * h1) + d1
        c = fx2

        raizformula =  b**2 - 4*a*c
        discri = cmath.sqrt(raizformula)

        denom1 = b + discri
        denom2 = b - discri 

        if abs(denom1) > abs(denom2):
            denominador = denom1
        else: 
            denominador = denom2
        
        if denominador == 0:
            break
            
        x3 = x2 - (2 * c / denominador)

        if abs(x3) != 0:
            error = abs((x3 - x2) /x3)
        else:
            error = 0  
         
        raiz = x3.real if isinstance(x3, complex) and abs(x3.imag) < tol else x3
        resultados.append((i, raiz, error))

        if error < tol:
            raiz_final = raiz
            break
        
        x0 = x1 
        x1 = x2 
        x2 = x3
        
    return resultados, raiz_final, len(resultados)
