import os
import re

import numpy as np
from scipy.optimize import minimize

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
    bounds = ((0, limit), (0, limit))

    distances = dict()
    for line in lines:
        xs, ys, xb, yb = list(map(int, re.findall(r"-?\d+", line)))
        distances[(xs, ys)] = manhattan_distance(xs, ys, xb, yb)

    def min_function(pair):
        tot = 0
        for (xs, ys), distance in distances.items():
            md = manhattan_distance(xs, ys, pair[0], pair[1]) - distance
            if md < 0:
                tot += md - 1
        return -tot

    def spread(start_x, start_y):

        to_see = set()
        to_see.add((start_x, start_y))
        seen = set()

        min_ff = 1e6

        while to_see:
            x, y = to_see.pop()
            seen.add((x, y))
            print(x,y)
            ff = min_function((x, y))
            min_ff = min(min_ff, ff)
            print(f"min func: {min_ff}, {ff}, seen: {len(seen)}", end="\r")
            if ff == 0:
                return (x, y)
            else:
                new_items = ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
                for new_item in new_items:
                    if new_item not in seen:
                        to_see.add(new_item)

    # 0 < x < limit
    # 0 < y < limit
    #  for s_i, d_i in S/D: abs(x-s_i(x)) + abs(y-s_i(y)) > d_i

    res = minimize(
        min_function,
        (limit / 2, limit / 2),
        method="Nelder-Mead",
        bounds=bounds,
        options={"maxiter": 100},
    )

    approx_x = int(res.x[0])
    approx_y = int(res.x[1])

    real_min = spread(approx_x, approx_y)

    return real_min[0] * 4000000 + real_min[1]


if __name__ == "__main__":
    test_types = [
        "example",
        "input",
    ]

    ylines = [10, 2000000]

    for test_type, yline in zip(test_types, ylines):
        print(f"\nInput type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            lines = file.readlines()
            # lines = file.read()

        # print("Part 1:", part1(lines, yline))
        print("Part 2:", part2(lines, yline))
