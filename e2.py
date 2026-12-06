#A*
import heapq

def astar(graph, start, goal, h):
    q = [(h[start], 0, start)]
    parent = {}
    cost = {start: 0}

    while q:
        f, g, node = heapq.heappop(q)

        if node == goal:
            path = [goal]
            while path[-1] in parent:
                path.append(parent[path[-1]])
            return path[::-1], g

        for next, c in graph[node]:
            new_cost = g + c

            if next not in cost or new_cost < cost[next]:
                cost[next] = new_cost
                parent[next] = node
                heapq.heappush(q, (new_cost + h[next], new_cost, next))

    return None, float('inf')


graph = {
    'A': [('B',1), ('C',3)],
    'B': [('D',3), ('E',6)],
    'C': [('F',5)],
    'D': [('G',2)],
    'E': [('G',1)],
    'F': [('G',2)],
    'G': []
}

h = {'A':6, 'B':5, 'C':4, 'D':2, 'E':1, 'F':2, 'G':0}

path, cost = astar(graph, 'A', 'G', h)

if path:
    print("Shortest Path:", " -> ".join(path))
    print("Total Cost:", cost)
else:
    print("No path found.")
