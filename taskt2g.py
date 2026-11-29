n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]

max_val = max(x for row in a for x in row)
winners = []

for i in range(n):
    if max_val in a[i]:
        winners.append(i)

print(len(winners))
print(*winners)