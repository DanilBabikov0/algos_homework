a = []
n, m = map(int, input().split())#4,5
for _ in range(n):
    a.append(list(map(int, input().split())))
#a = [[10, 7, 9, 8, 6], 
#     [15, 12, 14, 13, 11], 
#     [20, 17, 19, 18, 16], 
#     [5, 2, 4, 3, 1]]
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