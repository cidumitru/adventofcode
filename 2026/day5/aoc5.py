import sys
from pathlib import Path

input = (Path(__file__).parent / "input.txt").read_text()

ops = {
    "[7]": lambda v: v * 10 + 7,
    "[9]": lambda v: v * 10 + 9,
    "[*5]": lambda v: v * 5,
    "[*9]": lambda v: v * 9,
    "[1->9]": lambda v: int(str(v).replace("1", "9")),
    "[0->5]": lambda v: int(str(v).replace("0", "5")),
    "[/3]": lambda v: v // 3,
    "[oct]": lambda v: int(oct(v)[2:]),
    "[bksp]": lambda v: v // 10
}

# ops = {
#     "[9]": lambda v: v * 10 + 9,
#     "[*9]": lambda v: v * 9,
#     "[/2]": lambda v: v // 2,
#     "[1->9]": lambda v: int(str(v).replace("1", "9")),
#     "[oct]": lambda v: int(oct(v)[2:]),
#     "[bksp]": lambda v: v // 10,
# }

def compute_options_3_ops():
    distinct_sums = set()

    for op1 in ops.keys():
        v1 = ops[op1](0)
        distinct_sums.add(v1)

        for op2 in ops.keys():
            v2 = ops[op2](v1)
            distinct_sums.add(v2)

            for op3 in ops.keys():
                distinct_sums.add(ops[op3](v2))

    return sum(distinct_sums)

import sys

sys.setrecursionlimit(20000)

distinct_sums = set()

def compute_all_options(total=0):
    if total > 9999 or total in distinct_sums:
        return

    distinct_sums.add(total)

    for op in ops.values():
        compute_all_options(op(total))

compute_all_options(0)
print(sum(distinct_sums))  # 38417765 (8356 distinct values)