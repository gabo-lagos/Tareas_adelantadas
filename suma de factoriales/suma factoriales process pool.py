from concurrent.futures import ProcessPoolExecutor
import time

def factorial(n):
    f = 1
    for i in range(1, n + 1):
        f *= i
    return f

def ejecutar(idx, rango):
    print(f"Proceso {idx} ejecutando rango {rango}")
    total = 0
    for n in rango:
        total += factorial(n)
    return idx, total

if __name__ == '__main__':  
    inicio = time.time()

    rangos = [
    (1,        250000),
    (250001,  500000),
    (500001,  750000),
    (750001, 1000000)
]
    resultados = []

    with ProcessPoolExecutor() as executor:
        futuros = []
        for idx, r in enumerate(rangos):
            futuros.append(executor.submit(ejecutar, idx + 1, r))

        for futuro in futuros:
            try:
                resultados.append(futuro.result())
            except Exception as e:
                print("ERROR al recuperar resultado:", e)
                resultados.append(("ERROR", 0))

    fin = time.time()

    print("\n=== RESULTADO PROCESSPOOL ===")
    print("Tiempo total:", round(fin - inicio, 4), "s")

    for t, valor in resultados:
        print(f"Task {t}: {valor}")
