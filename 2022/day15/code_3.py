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


def part2(lines, yline):

    limit = 2 * yline

    extraborders_list = []

    for line in lines:
        xs, ys, xb, yb = list(map(int, re.findall(r"-?\d+", line)))
        extradistance = manhattan_distance(xs, ys, xb, yb) + 1

        extraborders = []

        for deltax in range(-extradistance, extradistance + 1):
            deltay = int(extradistance - np.abs(deltax))
            extraborders.append((xs + deltax, ys + deltay))
            if deltay>0:
                extraborders.append((xs + deltax, ys - deltay))

        extraborders_list.append(extraborders)

    inters = set(extraborders_list[0])
    for i in range(1, len(extraborders_list)):
        inters = inters.intersection(extraborders_list[i])

    print(inters)

    

    # 0 < x < limit
    # 0 < y < limit
    #  for s_i, d_i in S/D: abs(x-s_i(x)) + abs(y-s_i(y)) > d_i

    # return real_min[0] * 4000000 + real_min[1]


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

        # print("Part 1:", part1(lines, yline))
        print("Part 2:", part2(lines, yline))
