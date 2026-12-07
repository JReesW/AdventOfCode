with open("addenda/input04.txt.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]


def barcode(code: str) -> int:
    m = 1
    while m < len(code):
        mods = {}
        for i, c in enumerate(code):
            if c != '?':
                j = i % m
                if j not in mods:
                    mods[j] = c
                elif mods[j] != c:
                    break
        else:
            break
        m += 1
    return m


def part1():
    total = 0

    for line in lines:
        total += barcode(line)
    
    return total
    

def part2():
    code = "".join(lines)
    return barcode(code)


print(part1())
print(part2())
