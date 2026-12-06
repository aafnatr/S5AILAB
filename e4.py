#Map Coloring
graph = {
    'WA': 'NT SA', 'NT': 'WA SA Q',
    'SA': 'WA NT Q NSW V', 'Q': 'NT SA NSW',
    'NSW': 'SA Q V', 'V': 'SA NSW', 'T': ''
}
names = {'WA':'Western Australia', 'NT':'Northern Territory',
         'SA':'South Australia', 'Q':'Queensland',
         'NSW':'New South Wales', 'V':'Victoria', 'T':'Tasmania'}
colors = ['R', 'G', 'B']
color_names = {'R':'Red', 'G':'Green', 'B':'Blue'}
a = {}
def solve(i):
    if i == len(graph):
        return True
    s = list(graph)[i]
    for c in colors:
        if all(a.get(n) != c for n in graph[s].split()):
            a[s] = c
            if solve(i+1):
                return True
            a.pop(s)
    return False
solve(0)
print("Original Output:\n", a)
print("\nAustralian Map Coloring Solution:\n" + "-"*40)
for s in graph:
    print(f"{names[s]} ({s}) --> {color_names[a[s]]}")
