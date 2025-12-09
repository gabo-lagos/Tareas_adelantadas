import time

def suma_factoriales(N):
    suma = 0
    factorial = 1
    for i in range(1, N + 1):
        factorial *= i     
        suma += factorial
    return suma

N = 1000000  

inicio = time.time()
resultado = suma_factoriales(N)
fin = time.time()

tiempo_total = fin - inicio

print(f"Proceso completado para N = {N}")
print(f"Tiempo total de ejecución: {tiempo_total:.4f} segundos")