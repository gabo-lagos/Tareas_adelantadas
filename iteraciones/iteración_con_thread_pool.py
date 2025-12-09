import time
import random
from concurrent.futures import ThreadPoolExecutor, as_completed

def tarea(i):
    inicio = time.time()

    time.sleep(1)

    espera = random.uniform(0, 0.5)
    time.sleep(espera)

    fin = time.time()
    tiempo_total = fin - inicio

    return i, tiempo_total, espera

resultados = []

with ThreadPoolExecutor(max_workers=10) as executor:
    futuros = [executor.submit(tarea, i) for i in range(1, 21)]

    for futuro in as_completed(futuros):
        i, tiempo_total, espera = futuro.result()
        resultados.append((i, tiempo_total, espera))
        print(f"Tarea {i}: tiempo total = {tiempo_total:.3f} s (espera aleatoria = {espera:.3f} s)")


resultados.sort()

print("\nResultados finales (ordenados):")
for i, t, e in resultados:
    print(f" {i:02d}: total={t:.3f}s, aleatoria={e:.3f}s")