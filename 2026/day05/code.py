import os
import re

import numpy as np

# set the current dir to the script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def apply_change(start: str, button: str) -> str:
    if button.startswith("*"):
        mult = int(button[1:])
        return str(int(start) * mult)
    if button.startswith("/"):
        div = int(button[1:])
        return str(int(start) // div)
    if button == "oct":
        return oct(int(start))[2:]
    if button == "bksp":
        return "0" + start[:-1]
    if ">" in button:
        before, after = re.findall(r"\d+", button)
        return re.sub(before, after, start)
    else:
        return start + button


def apply_change_if_possible(start: str, button: str) -> str:

    result = apply_change(start, button)
    result = str(int(result))

    # print(start, button, result, f"{'not done' if len(result) > 4 else ''}")

    if len(result) > 4:
        return start
    else:
        return result


def apply_many_changes(start: str, buttons: list[str]) -> str:

    if len(buttons) == 0:
        return start

    temp = apply_change(start, buttons[0])
    # print(start, buttons[0], temp)

    return apply_many_changes(temp, buttons[1:])


def part1(lines):

    lines = lines.split(" ")
    buttons = [i.strip("[]") for i in lines]

    numbers = set()
    for b1 in buttons:
        for b2 in buttons:
            for b3 in buttons:
                num = apply_many_changes("0", [b1, b2, b3])
                numbers.add(int(num))

    return np.sum(list(numbers))


def part2(lines):

    lines = lines.split(" ")
    buttons = [i.strip("[]") for i in lines]

    to_see = set()
    seen = set()

    to_see.add("0")
    while to_see:
        elem = to_see.pop()
        seen.add(elem)
        for b in buttons:
            new = apply_change_if_possible(elem, b)
            if new not in seen:
                to_see.add(new)

    seen_list = [int(i) for i in seen]

    return np.sum(seen_list)


if __name__ == "__main__":
    test_types = [
        "example",
        "input",
    ]

    for test_type in test_types:
        print(f"\nInput type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            # lines = file.readlines()
            lines = file.read()

        print("Part 1:", part1(lines))
        print("Part 2:", part2(lines))
