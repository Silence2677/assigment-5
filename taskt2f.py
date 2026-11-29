n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]

max_val = max(x for row in a for x in row)
winners = 0

for row in a:
    if max_val in row:
        winners += 1

print(winners)