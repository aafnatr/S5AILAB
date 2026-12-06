#Alpha-Beta MiniMax
import math
tree = list(map(int, input("Enter 8 node values: ").split()))
def alphabeta(d, i, maxi, a, b):
    if d == 3:
        return tree[i]
    if maxi:
        best = -math.inf
        for k in range(2):
            v = alphabeta(d+1, 2*i+k, False, a, b)
            best = max(best, v)
            a = max(a, best)
            if a >= b:
                break
    else:
        best = math.inf
        for k in range(2):
            v = alphabeta(d+1, 2*i+k, True, a, b)
            best = min(best, v)
            b = min(b, best)
            if a >= b:
                break
    return best
print("Best Value:", alphabeta(0, 0, True, -math.inf, math.inf))
