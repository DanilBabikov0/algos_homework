import tracemalloc
import time
import random
from collections import deque
import sys

def generate_tree(n):
    """Генерирует случайное дерево с n вершинами"""
    graph = [[] for _ in range(n)]
    for i in range(1, n):
        parent = random.randint(0, i-1)
        graph[i].append(parent)
        graph[parent].append(i)
    return graph

def generate_queries(q, n):
    """Генерирует q случайных запросов (vi, di)"""
    queries = []
    for _ in range(q):
        vi = random.randint(1, n)
        # Ограничиваем расстояние разумными пределами (до 1000)
        # Иначе BFS будет слишком долгим
        di = random.randint(0, min(1000, n))
        queries.append((vi, di))
    return queries

def bfs_fast(graph, root, dist):
    """Оптимизированный BFS с ранним выходом"""
    if dist == 0:
        return [root]
    
    n = len(graph)
    visited = [False] * n
    visited[root] = True
    queue = deque([(root, 0)])
    
    result = []
    max_dist_reached = 0
    
    while queue:
        v, current_dist = queue.popleft()
        
        if current_dist == dist:
            result.append(v)
            continue
        
        # Обновляем максимальное достигнутое расстояние
        if current_dist > max_dist_reached:
            max_dist_reached = current_dist
        
        # Если мы уже прошли расстояние больше dist, но не нашли вершины,
        # то дальше искать бессмысленно - все следующие будут еще дальше
        if current_dist > dist:
            continue
        
        # Если максимальное расстояние уже превысило dist, но result пуст,
        # значит нужное расстояние недостижимо
        if max_dist_reached > dist and not result:
            return None
        
        for neighbor in graph[v]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append((neighbor, current_dist + 1))
    
    return result if result else None

# Увеличиваем лимит рекурсии если нужно
sys.setrecursionlimit(10**6)

# Параметры тестирования
n, q = 20000, 50000

print(f"Генерация дерева с {n} вершинами...")
graph = generate_tree(n)

print(f"Генерация {q} случайных запросов...")
queries = generate_queries(q, n)

print("Начало выполнения запросов...\n")
tracemalloc.start()
start = time.time()

# Счетчики для статистики
found_count = 0
not_found_count = 0
total_vertices_found = 0

# Для отслеживания прогресса
progress_step = q // 10  # Каждые 10%

for i in range(q):
    vi, di = queries[i]
    vi_zero = vi - 1
    
    # Оптимизация: если расстояние очень большое, сразу возвращаем None
    # Максимальное расстояние в дереве не может превышать n-1
    if di >= n:
        result = None
    else:
        result = bfs_fast(graph, vi_zero, di)
    
    if result is not None:
        found_count += 1
        total_vertices_found += len(result)
    else:
        not_found_count += 1
    
    # Выводим прогресс
    if (i + 1) % progress_step == 0:
        print(f"Прогресс: {i+1}/{q} запросов ({(i+1)/q*100:.0f}%)")

end = time.time() - start
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"\nСтатистика выполнения:")
print(f"Всего запросов: {q}")
print(f"Найдено решений: {found_count} ({found_count/q*100:.2f}%)")
print(f"Не найдено решений: {not_found_count} ({not_found_count/q*100:.2f}%)")
if found_count > 0:
    print(f"Среднее количество вершин в ответе: {total_vertices_found/found_count:.2f}")
print(f"Время выполнения: {end:.2f} сек")
print(f"Время на один запрос: {end * 1000 / q:.3f} мс")
print(f"Пиковое использование памяти: {peak / 1024:.2f} KB")