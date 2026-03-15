import random
import tracemalloc
import time

nums = []
for _ in range(1000000):
    nums.append(random.randint(-1000000, 1000000))

tracemalloc.start()
start = time.time()

max1 = max2 = max3 = -1000000
min1 = min2 = 1000000

for x in nums:
    if x > max1:
        max3 = max2
        max2 = max1
        max1 = x
    elif x > max2:
        max3 = max2
        max2 = x
    elif x > max3:
        max3 = x

    if x < min1:
        min2 = min1
        min1 = x
    elif x < min2:
        min2 = x

res1 = max1 * max2 * max3
res2 = min1 * min2 * max1
ans = max(res1, res2)
print(ans)

end = time.time()-start
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Время выполнения: {end * 1000:.3f} мс")
print(f"Использовано памяти: {peak / 1024:.2f} KB")