a = list(map(int, input().split()))
min_odd = None

for x in a:
    if x % 2 != 0 and (min_odd is None or x < min_odd):
        min_odd = x

print(min_odd if min_odd is not None else 0)