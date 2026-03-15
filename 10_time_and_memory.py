import tracemalloc
import time
import itertools

n = 19
k = n//2
m = n*(n - 1)//2

edges = []
adj = [[False] * n for _ in range(n)]
for u in range(n):
    for v in range(u + 1, n):
        edges.append((u, v))
        adj[u][v] = adj[v][u] = True

best_score = -1
best_team = None

tracemalloc.start()
start = time.time()

for team1 in itertools.combinations(range(n), k):
    team1_set = set(team1)
    score = 0
    for u, v in edges:
        if (u in team1_set and v in team1_set) or (u not in team1_set and v not in team1_set):
            score += 1
    if score > best_score:
        best_score = score
        best_team = team1

print(' '.join(str(x+1) for x in best_team))

end = time.time()-start
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Время выполнения: {end * 1000:.3f} мс")
print(f"Использовано памяти: {peak / 1024:.2f} KB")