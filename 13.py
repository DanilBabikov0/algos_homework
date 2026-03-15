n = int(input())

nums = []
for _ in range(n):
    nums.append(int(input()))

max1 = max2 = max3 = -1000000
min1 = min2 = 1000000

for x in nums:
    if x > max1:
        max3 = max2
        max2 = max1
        max1 = x
    elif x > max2:
        max3 = max2
        max2 = x
    elif x > max3:
        max3 = x

    if x < min1:
        min2 = min1
        min1 = x
    elif x < min2:
        min2 = x

res1 = max1 * max2 * max3
res2 = min1 * min2 * max1
ans = max(res1, res2)
print(ans)