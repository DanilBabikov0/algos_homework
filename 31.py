len_l = int(input())
n = int(input())
queries = []
while True:
    line = input().split()
    if line[0] == "-1":
        break
    l = int(line[0])
    r = int(line[1])
    mod = 0 if line[2] == 'even' else 1
    queries.append((l, r, mod))

