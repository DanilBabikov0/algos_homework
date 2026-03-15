def greater(a, b):
    if a[1] != b[1]:
        return a[1] > b[1]
    if a[2] != b[2]:
        return a[2] < b[2]
    return a[0] < b[0]

def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and greater(arr[left], arr[largest]):
        largest = left
    if right < n and greater(arr[right], arr[largest]):
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heapsort(arr):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

n = int(input())
participants = []
for _ in range(n):
    login, p, f = input().split()
    participants.append((login, int(p), int(f)))
#participants = [('alla', 4, 100), ('gena', 6, 1000), ('gosha', 2, 90), ('rita', 2, 90), ('timofey', 4, 80)]
heapsort(participants)

for i in range(n - 1, -1, -1):
    print(participants[i][0])