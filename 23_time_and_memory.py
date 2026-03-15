import random
import string
#import tracemalloc
import time

def random_login():
    return ''.join(random.choices(string.ascii_lowercase, k=random.randint(5, 10)))

n = 100000
random.seed(42)
participants = [(random_login(), random.randint(0, 10**9), random.randint(0, 10**9)) for _ in range(n)]

def greater(a, b):
    if a[1] != b[1]:
        return a[1] > b[1]
    if a[2] != b[2]:
        return a[2] < b[2]
    return a[0] < b[0]

def heapify(arr, n, i):
    while True:
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and greater(arr[left], arr[largest]):
            largest = left
        if right < n and greater(arr[right], arr[largest]):
            largest = right
        if largest == i:
            break
        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest

def heapsort(arr):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

#tracemalloc.start()
start = time.time()

heapsort(participants)

end = time.time() - start
#current, peak = tracemalloc.get_traced_memory()
#tracemalloc.stop()

print(f"Время выполнения: {end * 1000:.3f} мс")
#print(f"Использовано памяти: {peak / 1024:.2f} KB")
#Время выполнения: 992.085 мс
#Использовано памяти: 1.63 KB