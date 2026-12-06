#TSP
from itertools import permutations

cost = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(cost)
best = float('inf')

for p in permutations(range(1, n)):
    path = (0,) + p + (0,)
    total = sum(cost[path[i]][path[i+1]] for i in range(n))

    if total < best:
        best = total
        route = path

print("Shortest Path:", route)
print("Minimum Cost:", best)
