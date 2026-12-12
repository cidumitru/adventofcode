from collections import defaultdict, deque

input = open('input.txt').read().splitlines()
sample = open('sample.txt').read().splitlines()

instructions = input

position = defaultdict()

q = deque([])
for instruction in instructions:
    if "is at" in instruction:
        node_id, coords = instruction.replace(" ", "").split('isat')
        x, y = coords.split(',')

        position[node_id] = (int(x),int(y))
    else:
        q.append(instruction)


while "SHOVEL" not in position:
    instruction = q.popleft()

    if "is" in instruction and "from" in instruction:
        temp = instruction.replace("is", ";").replace("from", ";").replace(",", ";").replace(" ", "")
        to_node, x, y, from_node = temp.split(';')

        if to_node in position:
            continue

        if from_node in position and to_node not in position:
            position[to_node] = (position[from_node][0] + int(x), position[from_node][1] + int(y))
        else:
            q.append(instruction)

    elif "is between" in instruction and "and" in instruction:
        to_node, between_a, between_b = instruction.replace("is between", ";").replace("and", ";").replace(" ", "").split(';')

        if to_node in position:
            continue

        if (between_a not in position) or (between_b not in position):
            q.append(instruction)
            continue

        x1, y1 = position[between_a]
        x2, y2 = position[between_b]

        position[to_node] = ((x1 + x2) / 2, (y1 + y2) / 2)

print(position["SHOVEL"])