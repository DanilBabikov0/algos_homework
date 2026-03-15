import tracemalloc
import time

#Ввод данных

tracemalloc.start()
start = time.time()


end = time.time()-start
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Время выполнения: {end * 1000:.3f} мс")
print(f"Использовано памяти: {peak / 1024:.2f} KB")