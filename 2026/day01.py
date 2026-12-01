from collections import defaultdict


with open("addenda/input01.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]


def part1():
    ids = defaultdict(lambda: 0)
    for line in lines:
        ids[line] += 1
    ordered = sorted([(count, line) for line, count in ids.items()], reverse=True)
    top3 = [int(line) for _, line in ordered[:3]]
    return top3[0] * top3[1] * top3[2]


def part2():
    ids = defaultdict(lambda: 0)
    for line in lines:
        ids[line] += 1
    ordered = sorted([(count, line) for line, count in ids.items()])
    top3 = [int(line) for _, line in ordered[:3]]
    return top3[0] * top3[1] * top3[2]


print(part1())
print(part2())
