import numpy as np


def parse_lines(lines):

    params = []

    for line in lines:
        line = line.strip("\n")
        _, p = line.split(": ")
        params.append(p)

    return params


def solve_equation(a, b, c):
    return (-b + np.sqrt(b**2 - 4 * a * c)) / (2 * a)


def find_sum(n, len_seed):
    return int(n * (n + 1) / 2) + len_seed


def find_origin(start, len_seed):

    # find n_steps required to create value in "start"
    x = solve_equation(0.5, 0.5, -start + len_seed - 1)

    # required "x_right" steps
    x_right = int(np.ceil(x))
    x_left = x_right - 1

    # in total the number of letters present is now "window_right"
    window_right = find_sum(x_right, len_seed - 1)

    # since the letters are in reversed order,
    # their initial position is the opposite of the current one.
    # count position from the end
    position_in_window = window_right - start
    result = x_left + position_in_window

    return result


def part1(lines):

    params = parse_lines(lines)
    seed, start_ind, len_password = params
    len_seed = len(seed)
    start_ind = int(start_ind)
    len_password = int(len_password)

    password = []

    for goal in range(start_ind - 1, start_ind + len_password - 1):
        while goal >= len_seed:
            goal = find_origin(goal, len_seed)
        password.append(seed[goal])

    return "".join(password)


def part2(lines):

    params = parse_lines(lines)
    seed, start_ind, len_password = params
    len_seed = len(seed)
    start_ind = int(start_ind) + 100000000000000
    len_password = int(len_password)

    password = []

    for goal in range(start_ind - 1, start_ind + len_password - 1):
        while goal >= len_seed:
            goal = find_origin(goal, len_seed)
        password.append(seed[goal])

    return "".join(password)


if __name__ == "__main__":
    test_types = [
        "example",
        # "example_2",
        "input",
    ]

    for test_type in test_types:
        print(f"\nInput type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            lines = file.readlines()
            # lines = file.read()

        print("Part 1:", part1(lines))
        print("Part 2:", part2(lines))
