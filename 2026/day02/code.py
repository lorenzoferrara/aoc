import os
import numpy as np

# set the current dir to the script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def part1(lines):

    program = list(lines)
    # print(program)

    map_dict = {0: "r", 1: "o", 2: "y", 3: "g", 4: "b", 5: "v"}

    distance_dict = dict()

    for i in range(6):
        for j in range(6):
            val_i = map_dict[i]
            val_j = map_dict[j]
            if i == j:
                distance_dict[val_i, val_j] = 6
            elif j > i:
                distance_dict[val_i, val_j] = j - i
            else:
                distance_dict[val_i, val_j] = j + 6 - i

    cur_point = "r"
    total_distance = 0

    for step in program:
        next_point = step
        new_dist = distance_dict[cur_point, next_point]
        total_distance += new_dist
        cur_point = next_point

    return total_distance


def part2(lines):

    program = list(lines)
    # print(program)

    map_dict = {0: "r", 1: "o", 2: "y", 3: "g", 4: "b", 5: "v"}

    distance_dict = dict()

    for i in range(6):
        for j in range(6):
            val_i = map_dict[i]
            val_j = map_dict[j]
            if i == j:
                distance_dict[val_i, val_j] = 6
            elif j > i:
                distance_dict[val_i, val_j] = j - i
            else:
                distance_dict[val_i, val_j] = j + 6 - i

    cur_point = "r"
    total_distance = 0

    while "r" in program:
        program.remove("r")
        total_distance += 6

    for i in reversed(np.arange(1,6)):
        val_i = map_dict[i]
        while val_i in program:
            program.remove(val_i)
            total_distance += distance_dict[cur_point,val_i]
            cur_point = val_i

    return total_distance


if __name__ == "__main__":
    test_types = [
        "example",
        "example_2",
        "input",
    ]

    for test_type in test_types:
        print(f"\nTest type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            # lines = file.readlines()
            lines = file.read()

        print("Part 1:", part1(lines))
        print("Part 2:", part2(lines))
