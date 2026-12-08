from collections import defaultdict


with open("addenda/input06.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]


def get_connections() -> defaultdict:
    connections = defaultdict(set)
    
    for line in lines:
        a, bs = line.split('-')
        for b in bs.split(','):
            connections[a].add(b)
            connections[b].add(a)

    return connections


def get_distances(connections: defaultdict, starts: list[int]) -> dict:
    dists = {}
    check = []
    for k in starts:
        dists[k] = 0
        check.append(k)

    while check:
        c = check.pop(0)
        unchecked = [u for u in connections[c] if u not in dists]
        for u in unchecked:
            dists[u] = dists[c] + 1
            check.append(u)

    return dists


def part1():
    connections = get_connections()
    corner_dist = get_distances(connections, starts=[k for k, v in connections.items() if len(v) == 2])
    return max(corner_dist, key=corner_dist.get)


def part2():
    connections = get_connections()
    dists_1 = get_distances(connections, starts=['1'])
    dists_2 = get_distances(connections, starts=['2'])
    dists_3 = get_distances(connections, starts=['3'])

    x1, y1 = 47, 30
    x2, y2 = 29, 59
    x3, y3 = 56, 35
    d1, d2, d3 = dists_1["2026"], dists_2["2026"], dists_3["2026"]

    for y in range(100):
        for x in range(100):
            if (abs(x - x1) + abs(y - y1) == d1) and (abs(x - x2) + abs(y - y2) == d2) and (abs(x - x3) + abs(y - y3) == d3):
                return f"{x},{y}"


print(part1())
print(part2())
