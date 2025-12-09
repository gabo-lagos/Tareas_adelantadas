import time
import random

resultados = []

for i in range(20):
    inicio = time.time()
    time.sleep(1)

    espera = random.uniform(0, 0.5)
    time.sleep(espera)

    fin = time.time()
    tiempo_total = fin - inicio
    resultados.append(tiempo_total)

    print(f"Iteración {i+1}: tiempo total = {tiempo_total:.3f} s (espera aleatoria = {espera:.3f} s)")

print("\nResultados finales:")
for i, t in enumerate(resultados, 1):
    print(f" {i:02d}: {t:.3f} s")