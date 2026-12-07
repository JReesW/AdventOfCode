from itertools import product


with open("addenda/input05.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]


def handle_button(display: int, button: str) -> int:
    result = display
    if len(button) == 1:
        result = int(str(display) + button)
    elif button[0] == '*':
        result = display * int(button[1])
    elif button[0] == '/':
        result = display // int(button[1])
    elif button[1] == '-':
        result = int(str(display).replace(button[0], button[3]))
    elif button == 'oct':
        result = int(oct(display)[2:])
    elif button == 'bksp':
        if display < 10: result = 0
        else: result = int(str(display)[:-1])
    return result if result < 10000 else display


def part1():
    buttons = [b[1:-1] for b in lines[0].split()]

    found = set()
    for a, b, c in product(buttons, repeat=3):
        found.add(handle_button(handle_button(handle_button(0, a), b), c))
    return sum(found)
    

def part2():
    buttons = [b[1:-1] for b in lines[0].split()]

    found = {0}
    stack = [0]

    while stack:
        n = stack.pop(0)

        for button in buttons:
            res = handle_button(n, button)
            if res not in found:
                found.add(res)
                stack.append(res)

    return sum(found)


print(part1())
print(part2())
