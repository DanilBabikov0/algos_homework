import tracemalloc
import time

tracemalloc.start()
start = time.time()

n = int(input())
in_l = []
out_l = []

for _ in range(n):
    line = input().split()
    if line[0] == '+':
        tracemalloc.start()
        start = time.time()
        num = int(line[1])
        if in_l == []:
            in_l.append((num, num))
        else:
            cur_min = in_l[-1][1]
            if num < cur_min:
                in_l.append((num, num))
            else:
                in_l.append((num, cur_min))

        end = time.time()-start
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(f"Время выполнения добавления: {end * 1000:.3f} мс")
        print(f"Использовано памяти: {peak / 1024:.2f} KB")
    elif line[0] == '-':
        tracemalloc.start()
        start = time.time()
        if out_l != []:
            out_l.pop()
        else:
            while in_l:
                val, _ = in_l.pop()
                if not out_l:
                    out_l.append([val, val])
                else:
                    cur_min = out_l[-1][1]
                    if val < cur_min:
                        out_l.append([val, val])
                    else:
                        out_l.append([val, cur_min])
            out_l.pop()
        end = time.time()-start
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(f"Время выполнения удаления: {end * 1000:.3f} мс")
        print(f"Использовано памяти: {peak / 1024:.2f} KB")
    elif line[0] == '?':
        tracemalloc.start()
        start = time.time()
        min_in = in_l[-1][1] if in_l else None
        min_out = out_l[-1][1] if out_l else None
        if min_in is None:
            res = min_out
        elif min_out is None:
            res = min_in
        else:
            res = min(min_in, min_out)
        print(res)
        end = time.time()-start
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(f"Время выполнения минимума: {end * 1000:.3f} мс")
        print(f"Использовано памяти: {peak / 1024:.2f} KB")
