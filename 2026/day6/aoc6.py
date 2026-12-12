from collections import defaultdict, deque

input = open('input.txt').read()

graph = defaultdict(list)
lines = input.strip().splitlines()

for line in lines:
    source, targetsStr = line.split('-')
    targets = targetsStr.split(',')

    for target in targets:
        graph[source].append(target)
        graph[target].append(source)


corners = [node for node, connections in graph.items() if len(connections) == 2]

def compute_distances(nodes, start):
    q = deque([(start, 0)])
    distance_map = {}

    while q:
        node, distance = q.popleft()

        if node in distance_map:
            continue

        distance_map[node] = distance

        for child in nodes[node]:
            if child not in distance_map:
                q.append((child, distance + 1))


    return distance_map

maps = []
for corner in corners:
    maps.append(compute_distances(graph, corner))

for key in graph.keys():
    if maps[0][key] == maps[1][key] == maps[2][key] == maps[3][key]:
        print("center", key)
        break

