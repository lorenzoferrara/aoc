import os

import numpy as np

# set the current dir to the script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def has_square(matrix, i, j, side):
    L = len(matrix)
    if i + side >= L:
        return False
    if j + side >= L:
        return False
    if (
        (matrix[i][j] == "#")
        and (matrix[i][j + side] == "#")
        and (matrix[i + side][j] == "#")
        and (matrix[i + side][j + side] == "#")
    ):
        return True
    return False


def point_order(pair):
    return pair[0] * 1000 + pair[1]


def rotated_squares(matrix):
    L = len(matrix)

    all_vertices = set()

    for i in range(L):
        for j in range(L):
            print(f"{(i * L + j) / (L**2):.2%}", end="\r")
            if matrix[i][j] == "#":
                found_vertices = rotated_squares_in_ij(matrix, i, j)
                all_vertices = all_vertices.union(found_vertices)

    return len(all_vertices)


def rotated_squares_in_ij(matrix, row, col):
    L = len(matrix)

    found_vertices = set()

    for side in range(1, L - col):
        for aletta in np.arange(-row, L - row):
            p1_i, p1_j = row, col
            p2_i, p2_j = row + aletta, col + side
            p3_i, p3_j = row + side, col - aletta
            p4_i, p4_j = row + side + aletta, col + side - aletta
            if (
                (0 <= p2_i < L)
                and (0 <= p2_j < L)
                and (0 <= p3_i < L)
                and (0 <= p3_j < L)
                and (0 <= p4_i < L)
                and (0 <= p4_j < L)
                and (matrix[p2_i][p2_j] == "#")
                and (matrix[p3_i][p3_j] == "#")
                and (matrix[p4_i][p4_j] == "#")
            ):
                square_vertices = frozenset(
                    [
                        (p1_i, p1_j),
                        (p2_i, p2_j),
                        (p3_i, p3_j),
                        (p4_i, p4_j),
                    ]
                )
                found_vertices.add(square_vertices)

    return found_vertices


def part1(lines):

    matrices = []
    cur_matrix = []
    for line in lines:
        if len(line) < 2:
            matrices.append(cur_matrix)
            cur_matrix = []
        else:
            cur_matrix.append(list(line)[:-1])
    matrices.append(cur_matrix)

    for matrix in matrices:
        total_squares = 0

        L = len(matrix)
        for i in range(L):
            for j in range(L):
                for size in range(1, L):
                    if has_square(matrix, i, j, size):
                        total_squares += 1

        print(f"TOTAL SQUARES: {total_squares}")
    return total_squares


def part2(lines):

    matrices = []
    cur_matrix = []
    for line in lines:
        if len(line) < 2:
            matrices.append(cur_matrix)
            cur_matrix = []
        else:
            cur_matrix.append(list(line)[:-1])
    matrices.append(cur_matrix)

    for matrix in matrices:
        total_squares = rotated_squares(matrix)
        print(f"TOTAL SQUARES: {total_squares}")
    return total_squares


if __name__ == "__main__":
    test_types = [
        "example",
        "example_2",
        "input",
    ]

    for test_type in test_types:
        print(f"\nInput type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            lines = file.readlines()
            # lines = file.read()

        print("Part 1:", part1(lines))
        print("Part 2:", part2(lines))
