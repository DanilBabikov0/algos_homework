import random
import tracemalloc
import time

#data =  list(map(int, input().split())) # [1, 2, 6, 8, 7, 3, 0, 4, 1, 6, 2, 3, 9, 0]
#zero_index = data.index(0)
A = [random.randint(1, 20000) for _ in range(20000)]
B = [random.randint(1, 20000) for _ in range(20000)]
#sym_diff = set(A) ^ set(B)
#print(sym_diff)

tracemalloc.start()
start = time.time()

l = [0] * 20001
for val in A:
    l[val] = 1
for val in B:
    if l[val] == 0:
        l[val] = 2
    elif l[val] == 1:
        l[val] = 3

res = [i for i in range(1, 20001) if l[i] == 1 or l[i] == 2]
#print(len(res))
#sym_diff = set(A) ^ set(B)
#print(len(sym_diff))

end = time.time()-start
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Время выполнения: {end * 1000:.3f} мс")
print(f"Использовано памяти: {peak / 1024:.2f} KB")