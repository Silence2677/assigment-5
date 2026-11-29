n, m = map(int, input().split())

best_score = None
winner = 0

for i in range(n):
    row = list(map(int, input().split()))
    score = (max(row), sum(row))
    if best_score is None or score > best_score:
        best_score = score
        winner = i

print(winner)