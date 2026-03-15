import itertools

n, k, m = map(int, input().split())
edges = []
adj = [[False] * n for _ in range(n)]
for _ in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    edges.append((u, v))
    adj[u][v] = adj[v][u] = True

best_score = -1
best_team = None

for team1 in itertools.combinations(range(n), k):
    team1_set = set(team1)
    score = 0
    for u, v in edges:
        if (u in team1_set and v in team1_set) or (u not in team1_set and v not in team1_set):
            score += 1
    if score > best_score:
        best_score = score
        best_team = team1

for i in best_team:
    print(i+1,end = " ")
