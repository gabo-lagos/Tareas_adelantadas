import time
import random
from multiprocessing import Pool

def simular_bloqueo(_):
    inicio = time.time()

    time.sleep(1)

    espera = random.uniform(0, 0.5)
    time.sleep(espera)

    fin = time.time()
    tiempo_total = fin - inicio
    return tiempo_total, espera


if __name__ == '__main__':
    with Pool(10) as pool:

        resultados = pool.map(simular_bloqueo, range(20))

    for i, (tiempo_total, espera) in enumerate(resultados, 1):
        print(f"Iteración {i}: tiempo total = {tiempo_total:.3f} s (espera aleatoria = {espera:.3f} s)")

    print("\nResultados finales:")
    for i, (tiempo_total, _) in enumerate(resultados, 1):
        print(f" {i:02d}: {tiempo_total:.3f} s")
