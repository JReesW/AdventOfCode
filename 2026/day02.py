with open("addenda/input02.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]


def robot(program: str) -> int:
    mods = {c: n for n, c in enumerate("roygbv")}
    dist = 0

    for c in program:
        m = dist % 6
        t = mods[c]
        if m >= t: t += 6
        dist += t - m

    return dist


def part1():
    program = lines[0]
    return robot(program)
    

def part2():
    program = sorted(lines[0], key=lambda c: "rvbgyo".index(c))
    return robot(program)


print(part1())
print(part2())
