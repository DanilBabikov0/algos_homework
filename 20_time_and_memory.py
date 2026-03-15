import tracemalloc
import time
import random

def generate_matrix(n,m):
    random.seed(42)
    original = [[(i * m + j + 1) for j in range(m)] for i in range(n)]
    row_perm = list(range(n))
    random.shuffle(row_perm)
    col_perm = list(range(m))
    random.shuffle(col_perm)
    shuffled_rows = [original[r] for r in row_perm]
    return [[row[col_perm[j]] for j in range(m)] for row in shuffled_rows]

n, m = 250, 250
a = generate_matrix(n, m)

tracemalloc.start()
start = time.time()

ops = []

for i in range(n):
    target = i * m + 1
    found = None
    for r in range(n):
        if target in a[r]:
            found = r
            break
    if found != i:
        a[i], a[found] = a[found], a[i]
        ops.append(f'R {i + 1} {found + 1}')

for j in range(m):
    target = j + 1
    found = None
    for c in range(m):
        if a[0][c] == target:
            found = c
            break
    if found != j:
        for r in range(n):
            a[r][j], a[r][found] = a[r][found], a[r][j]
        ops.append(f'C {j + 1} {found + 1}')

print(len(ops))
for op in ops:
    print(op)

end = time.time()-start
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Время выполнения: {end * 1000:.3f} мс")
print(f"Использовано памяти: {peak / 1024:.2f} KB")