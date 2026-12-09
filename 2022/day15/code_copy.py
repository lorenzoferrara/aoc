import os
import re

import numpy as np

# set the current dir to the script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def manhattan_distance(xs, ys, xb, yb):
    return np.abs(xs - xb) + np.abs(ys - yb)


def part1(lines, yline):

    impossible_points = set()

    for line in lines:
        xs, ys, xb, yb = list(map(int, re.findall(r"-?\d+", line)))
        distance = manhattan_distance(xs, ys, xb, yb)

        shift = 0

        while manhattan_distance(xs, ys, xs + shift, yline) <= distance:
            impossible_points.add(xs + shift)
            impossible_points.add(xs - shift)
            shift += 1

    for line in lines:
        xs, ys, xb, yb = list(map(int, re.findall(r"-?\d+", line)))
        if ys == yline and xs in impossible_points:
            impossible_points.remove(xs)
        if yb == yline and xb in impossible_points:
            impossible_points.remove(xb)

    return len(impossible_points)


def is_possible(distances, x, y):

    for (xs, ys), distance in distances.items():
        if manhattan_distance(xs, ys, x, y) <= distance:
            return False
    return True


def part2(lines, yline):

    limit = 2 * yline

    distances = dict()

    for line in lines:
        xs, ys, xb, yb = list(map(int, re.findall(r"-?\d+", line)))
        distances[(xs, ys)] = manhattan_distance(xs, ys, xb, yb)

    for x in range(limit):
        for y in range(limit):
            print(f"{(x * limit + y) / (limit * limit):.2%}", end="\r")
            if is_possible(distances, x, y):
                print(x,y)
                return x * 4000000 + y


if __name__ == "__main__":
    test_types = [
        "example",
        # "input",
    ]

    ylines = [10, 2000000]

    for test_type, yline in zip(test_types, ylines):
        print(f"\nInput type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            lines = file.readlines()
            # lines = file.read()

        print("Part 1:", part1(lines, yline))
        print("Part 2:", part2(lines, yline))
