import time
import random
import threading
import multiprocessing
import asyncio

def consulta_bd(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} - Inicio consulta, durará {tiempo}s")
    time.sleep(tiempo)
    print(f"{nombre} - Consulta finalizada")

def ejecutar_threads():
    print("\n--- Ejecutando con threads ---")
    threads = []
    for i in range(3):
        t = threading.Thread(target=consulta_bd, args=(f"Hilo {i+1}",))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print("--- Threads finalizados ---")

def ejecutar_procesos():
    print("\n--- Ejecutando con procesos ---")
    procesos = []
    for i in range(3):
        p = multiprocessing.Process(target=consulta_bd, args=(f"Proceso {i+1}",))
        procesos.append(p)
        p.start()
    for p in procesos:
        p.join()
    print("--- Procesos finalizados ---")

async def consulta_bd_async(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} - Inicio consulta async, durará {tiempo}s")
    await asyncio.sleep(tiempo)
    print(f"{nombre} - Consulta async finalizada")

async def ejecutar_asyncio():
    print("\n--- Ejecutando con asyncio ---")
    tareas = [consulta_bd_async(f"Tarea async {i+1}") for i in range(3)]
    await asyncio.gather(*tareas)
    print("--- Asyncio finalizado ---")

if __name__ == "__main__":

    import time

    start = time.time()
    ejecutar_threads()
    print(f"Tiempo total con threads: {time.time() - start:.2f} segundos\n")

    start = time.time()
    ejecutar_procesos()
    print(f"Tiempo total con procesos: {time.time() - start:.2f} segundos\n")

    start = time.time()
    asyncio.run(ejecutar_asyncio())
    print(f"Tiempo total con asyncio: {time.time() - start:.2f} segundos")
