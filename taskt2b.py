n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]

symmetric = True
for i in range(n):
    for j in range(i + 1, n):
        if a[i][j] != a[j][i]:
            symmetric = False
            break
    if not symmetric:
        break

print("yes" if symmetric else "no")