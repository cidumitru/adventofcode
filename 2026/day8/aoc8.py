input = open("input.txt").read().splitlines()

def solve1(seed, start, length):
    s = list(seed)
    i = 0
    start -= 1

    while len(s) < start + length:
        for j in range(i + i, i - 1, -1):
            s.append(s[j])
        i += 1

    return "".join(s[start:start + length])

print(solve1("abcde", 60, 8))
print(solve1(input[0], int(input[1]), int(input[2])))