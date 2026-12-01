import os

import numpy as np

# set the current dir to the script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def part1(lines):

    def second_item(pair):
        return pair[1]

    found = dict()

    for i in lines:
        i = int(i)
        if i in found:
            found[i] += 1
        else:
            found[i] = 1

    found_list = [[i, j] for i, j in found.items()]
    found_list = sorted(found_list, key=second_item, reverse=True)[:3]

    numbers = [i for i, j in found_list]
    return np.prod(numbers)


def part2(lines):

    def second_item(pair):
        return pair[1]

    found = dict()

    for i in lines:
        i = int(i)
        if i in found:
            found[i] += 1
        else:
            found[i] = 1

    found_list = [[i, j] for i, j in found.items()]
    found_list = sorted(found_list, key=second_item, reverse=False)[:3]

    numbers = [i for i, j in found_list]
    return np.prod(numbers)


if __name__ == "__main__":
    test_types = [
        "example",
        "input",
    ]

    for test_type in test_types:
        print(f"\nTest type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            lines = file.readlines()

        print("Part 1:", part1(lines))
        print("Part 2:", part2(lines))
