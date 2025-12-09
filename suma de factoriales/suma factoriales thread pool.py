import time
from concurrent.futures import ThreadPoolExecutor
import threading

# Suma de factoriales en un rango
def suma_factoriales_rango(inicio, fin):
    factorial = 1
    suma = 0

    # Si no empezamos desde 1, debemos calcular el factorial previo:
    # factorial = (inicio-1)!
    if inicio > 1:
        f = 1
        for i in range(1, inicio):
            f *= i
        factorial = f

    for i in range(inicio, fin + 1):
        factorial *= i
        suma += factorial

    return suma


# Definición de tareas
tareas = [
    (1,        250000),
    (250001,  500000),
    (500001,  750000),
    (750001, 1000000)
]

inicio_total = time.time()

resultados = []
errores = []

def ejecutar_tarea(idx, rango):
    inicio, fin = rango
    try:
        print(f"Task {idx}: ejecutando rango [{inicio}, {fin}] en hilo {threading.current_thread().name}")
        inicio_t = time.time()
        r = suma_factoriales_rango(inicio, fin)
        fin_t = time.time()
        print(f"Task {idx}: completada en {fin_t - inicio_t:.4f} s")
        return r
    except Exception as e:
        print(f"Task {idx}: ERROR -> {e}")
        errores.append((idx, str(e)))
        return None


# Ejecución con 4 workers
with ThreadPoolExecutor(max_workers=4) as executor:
    futuros = []
    for idx, rango in enumerate(tareas, start=1):
        futuros.append(executor.submit(ejecutar_tarea, idx, rango))

    # Obtener resultados
    for futuro in futuros:
        resultados.append(futuro.result())

fin_total = time.time()

print("\n==== EXPERIMENTO FINALIZADO ====")
print(f"Tiempo total del proceso: {fin_total - inicio_total:.4f} segundos")

print("\nResultados por tarea:")
for i, r in enumerate(resultados, start=1):
    print(f"  Task {i}: {'OK' if r is not None else 'ERROR'}")

if errores:
    print("\nErrores detectados:")
    for e in errores:
        print(f"  Task {e[0]} -> {e[1]}")
