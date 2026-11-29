n, m = map(int, input().split())
a = []

for i in range(n):
    a.append([i * j for j in range(m)])

for row in a:
    print(*row)