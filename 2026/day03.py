with open("addenda/input03.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]


grid = [[c for c in line] for line in lines]
width, height = len(grid[0]), len(grid)
in_bounds = lambda x, y: 0 <= x < width and 0 <= y < height

straight = 0
diagonal = 0
for y, row in enumerate(grid):
    for x, tile in enumerate(row):
        if tile == '#':
            for dy, row2 in enumerate(grid[y:]):
                # dy += 1
                for dx, tile2 in enumerate(row2[x+1:]):
                    dx += 1
                    if tile2 == '#':
                        if in_bounds(x + dx - dy, y + dy + dx) and in_bounds(x - dy, y + dx):
                            if grid[y + dy + dx][x + dx - dy] == '#' and grid[y + dx][x - dy] == '#':
                                if dy == 0: straight += 1
                                else: diagonal += 1


def part1():
    return straight
    

def part2():
    return straight + diagonal


print(part1())
print(part2())
