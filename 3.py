data =  list(map(int, input().split())) # [1, 2, 6, 8, 7, 3, 0, 4, 1, 6, 2, 3, 9, 0]
zero_index = data.index(0)
A = data[:zero_index]
B = data[zero_index+1:-1]

#sym_diff = set(A) ^ set(B)
#print(sym_diff)

l = [0] * 20001
for val in A:
    l[val] = 1
for val in B:
    if l[val] == 0:
        l[val] = 2
    elif l[val] == 1:
        l[val] = 3

res = [i for i in range(1, 20001) if l[i] == 1 or l[i] == 2]
print(res)