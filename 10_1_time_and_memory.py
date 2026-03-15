import tracemalloc
import time

n = 19
k = n//2
m = 10

neighbours = [0] * n

for _ in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    neighbours[u] |= 1 << v
    neighbours[v] |= 1 << u

tracemalloc.start()
start = time.time()

full = (1 << n) - 1

best_cross = m + 1
best_mask = 0

mask = (1 << k) - 1 #сдвигаем на k и -1 получаем k единиц

while mask < (1 << n):
    cross = 0
    m = mask
    while m:
        lsb = m & -m #-m это инверированная m с добалением 1 в итоге получаем самый правый бит 1 
        i = (lsb.bit_length() - 1) #узнаем участника самого правого
        cross += (neighbours[i] & (full ^ mask)).bit_count() #кол-во знакомых самого правго участника в другой команде
        m -= lsb #убираем последниго участиника
    # таким образом получили маску знакоымых в другой команде
    if cross < best_cross: 
        best_cross = cross
        best_mask = mask
    # смещяем маску влево так что бы было k единиц
    smallest = mask & -mask
    ripple = mask + smallest
    if ripple >= (1 << n): #если у самого края маски то все
        break
    ones = mask ^ ripple
    ones = (ones >> 2) // smallest
    mask = ripple | ones

result = [str(i + 1) for i in range(n) if (best_mask >> i) & 1] #выводим номера маски с единцами

print(*result)

end = time.time()-start
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Время выполнения: {end * 1000:.3f} мс")
print(f"Использовано памяти: {peak / 1024:.2f} KB")