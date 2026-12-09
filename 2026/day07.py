from z3 import Real, Solver, sat  # sigh...


with open("addenda/input07.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]


class Information:
    def calc(self, registry: dict[str, Information]): pass


class Location(Information):
    def __init__(self, x, y):
        self.x, self.y = x, y

    def calc(self, registry):
        return self.x, self.y


class Translation(Information):
    def __init__(self, dx, dy, anchor):
        self.dx, self.dy = dx, dy
        self.anchor = anchor

    def calc(self, registry):
        x, y = registry[self.anchor].calc(registry)
        return x + self.dx, y + self.dy


class Between(Information):
    def __init__(self, anchor1, anchor2):
        self.anchor1, self.anchor2 = anchor1, anchor2

    def calc(self, registry):
        x1, y1 = registry[self.anchor1].calc(registry)
        x2, y2 = registry[self.anchor2].calc(registry)
        return (x1 + x2) // 2, (y1 + y2) // 2


def part1():
    registry: dict[str, Information] = {}
        
    for line in lines:
        if "is at" in line:
            node, coords = line.split(" is at ")
            x, y = map(int, coords.split(','))
            registry[node] = Location(x, y)
        elif "between" in line:
            node, anchors = line.split(" is between ")
            anchor1, anchor2 = anchors.split(" and ")
            registry[node] = Between(anchor1, anchor2)
        else:
            node, rest = line.split(" is ")
            offset, anchor = rest.split(" from ")
            dx, dy = map(int, offset.split(','))
            registry[node] = Translation(dx, dy, anchor)

    sx, sy = registry["SHOVEL"].calc(registry)
    return f"{sx},{sy}"


def part2():
    variables = {}
    constraints = []

    def check_vars(name: str):
        if f"{name}-x" not in variables:
            variables[f"{name}-x"] = Real(f"{name}-x")
            variables[f"{name}-y"] = Real(f"{name}-y")
        return variables[f"{name}-x"], variables[f"{name}-y"]

    for line in lines:
        if "is at" in line:
            node, coords = line.split(" is at ")
            x, y = map(int, coords.split(','))

            nx, ny = check_vars(node)
            constraints.append(nx == x)
            constraints.append(ny == y)
        elif "between" in line:
            node, anchors = line.split(" is between ")
            anchor1, anchor2 = anchors.split(" and ")

            nx, ny = check_vars(node)
            a1x, a1y = check_vars(anchor1)
            a2x, a2y = check_vars(anchor2)
            constraints.append(nx * 2 == (a1x + a2x))
            constraints.append(ny * 2 == (a1y + a2y))
        else:
            node, rest = line.split(" is ")
            offset, anchor = rest.split(" from ")
            dx, dy = map(int, offset.split(','))

            nx, ny = check_vars(node)
            ax, ay = check_vars(anchor)
            constraints.append(nx == ax + dx)
            constraints.append(ny == ay + dy)

    s = Solver()
    for constraint in constraints:
        s.add(constraint)

    result = s.check()
    if result == sat:
        model = s.model()
        x, y = check_vars("X")
        return f"{model.eval(x)},{model.eval(y)}"


print(part1())
print(part2())
