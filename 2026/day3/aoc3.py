from typing import List

def find_squares(arr: List[List[str]]) -> int:
    count = 0
    ROWS, COLS = len(arr), len(arr[0])
    MAX_SIDE = min(ROWS, COLS)


    for r in range(ROWS):
        for c in range(COLS):
            for d in range(1, MAX_SIDE):
                if r + d >= ROWS or c + d >= COLS: break

                for w in range(d):
                               # top left
                    if         (arr[r][c + w] == "#"
                               # top right
                            and arr[r + w][c + d] == "#"
                               # bottom right
                            and arr[r + d][c + d - w] == "#"
                               # bottom left
                            and arr[r + d - w][c] == "#"):
                        count += 1

    return count

