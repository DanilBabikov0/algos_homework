from collections import deque

def bfs(graph, root, dist):
    if dist == 0:
        return [root]
    
    visited = [False] * len(graph)
    visited[root] = True
    queue = deque([(root, 0)])
    
    result = []
    
    while queue:
        v, current_dist = queue.popleft()
        
        if current_dist == dist:
            result.append(v)
            continue
        
        if current_dist > dist:
            continue
        
        for neighbor in graph[v]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append((neighbor, current_dist + 1))
    
    return result if result else None

n, q = map(int, input().split())
graph = [[] for _ in range(n)]
for _ in range(n - 1):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    graph[u].append(v)
    graph[v].append(u)

for _ in range(q):
    vi, di = map(int, input().split())
    vi -= 1
    
    result = bfs(graph, vi, di)

    if result is not None:
        for res in result:
            print(res+1, end=" ")
        print()
    else:
        print(0)