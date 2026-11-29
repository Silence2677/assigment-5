a = list(map(int, input().split()))
min_pos = None

for x in a:
    if x > 0 and (min_pos is None or x < min_pos):
        min_pos = x

print(min_pos)