n, m = map(int, input().split())

max_val = None
best_i = 0
best_j = 0

for i in range(n):
    row = list(map(int, input().split()))
    for j in range(m):
        if max_val is None or row[j] > max_val:
            max_val = row[j]
            best_i = i
            best_j = j

print(max_val)
print(best_i, best_j)