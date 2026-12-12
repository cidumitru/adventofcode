from collections import deque
from itertools import product
from pathlib import Path


def can_cover(s: str, instructions):
    i, j = 0, 0

    while i < len(s):
        if s[i] == instructions[j] or s[i] == "?":
            i += 1
            j = (j + 1) % len(instructions)
        else:
            return False

    return True

def min_instructions(s: str) -> int:
    if not s:
        return 0

    colors = ["r", "o", "y", "g", "b", "v"]
    queue = deque([[]])

    while queue:
        path = queue.popleft()
        print("evaluating", path)
        # Check current path before expanding longer ones
        if path and can_cover(s, path):
            return len(path)

        # Stop expanding past len(s), since len(s) is the worst-case bound
        if len(path) < len(s):
            for color in colors:
                queue.append(path + [color])

    return len(s)

input = (Path(__file__).parent / "input.txt").read_text()

input_single_line = "".join(input.strip().splitlines())

total_instructions = min_instructions(input_single_line)

# for i, line in enumerate(input.strip().splitlines()):
#     instr = min_instructions(line.strip())
#     print(i, line, instr)
#     total_instructions += instr

# 7918
# print(total_instructions)