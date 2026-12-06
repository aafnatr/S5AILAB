#8 Puzzle Problem
from collections import deque
goal = [[1,2,3], [4,5,6], [7,8,0]]
def bfs(start):
    q = deque([(start, [start])])
    visited = []
    while q:
        state, path = q.popleft()
        if state in visited:
            continue
        visited.append(state)
        if state == goal:
            return path
        for i in range(3):
            for j in range(3):
                if state[i][j] == 0:
                    x, y = i, j
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 3 and 0 <= ny < 3:
                new = [row[:] for row in state]
                new[x][y], new[nx][ny] = new[nx][ny], new[x][y]
                if new not in visited:
                    q.append((new, path + [new]))
    return None
def print_state(state):
    for row in state:
        print(row)
    print()
start = [[1,2,3], [4,6,0], [7,5,8]]
print("Initial State:")
print_state(start)
solution = bfs(start)
if solution:
    print("Solution Found!")
    print("Number of Moves =", len(solution)-1)
    for i, state in enumerate(solution):
        print("Step", i)
        print_state(state)
else:
    print("No solution exists.")
