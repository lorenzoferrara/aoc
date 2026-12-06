from collections import defaultdict

import numpy as np


def create_matrix(connections, print_matrix=False):

    num_list = [int(key) for key in connections]

    L = int(np.sqrt(len(num_list)))

    for key, items in connections.items():
        if len(items) == 2:
            corner = key
            break

    matrix = np.full((L, L), "", dtype=object)
    matrix[0, 0] = corner
    adj = connections[corner]
    matrix[0, 1] = adj[0]
    matrix[1, 0] = adj[1]

    if print_matrix:
        print(matrix)

    for row in range(L - 1):
        for col in range(1, L - 1):
            # fill 1) matrix[row+1, col] and 2) matrix[row, col+1]
            adj_top = connections[matrix[row, col]]
            adj_bottom = connections[matrix[row + 1, col - 1]]
            if print_matrix:
                print(
                    f"top: {matrix[row, col]}->{adj_top}, bottom: {matrix[row + 1, col - 1]}->{adj_bottom}"
                )
            adj_top.remove(matrix[row, col - 1])
            adj_bottom.remove(matrix[row, col - 1])
            common_elem = set(adj_top).intersection(set(adj_bottom)).pop()
            matrix[row + 1, col] = common_elem
            # print(f"{row}, {col} - common: {common_elem}")

            remaining_conn = set(adj_top).difference(set(adj_bottom)).pop()
            # print(f"{row}, {col} - remaining: {remaining_conn}")
            matrix[row, col + 1] = remaining_conn

            if col == 1 and row < L - 2:
                adj_bottom.remove(matrix[row + 1, col])
                firstelem_newline = adj_bottom.pop()
                matrix[row + 2, col - 1] = firstelem_newline

            if print_matrix:
                print(matrix)

    return matrix


def part1(lines):

    connections = defaultdict(list)

    for line in lines:
        left, right = line.strip("\n").split("-")
        right = right.split(",")
        connections[left].extend(right)
        for r in right:
            connections[r].append(left)

    num_list = [int(key) for key in connections]
    L = int(np.sqrt(len(num_list)))

    matrix = create_matrix(connections)
    center = L // 2
    return matrix[center, center]


def part2(lines, coord_f, goal):

    connections = defaultdict(list)

    for line in lines:
        left, right = line.strip("\n").split("-")
        right = right.split(",")
        connections[left].extend(right)
        for r in right:
            connections[r].append(left)

    num_list = [int(key) for key in connections]
    L = int(np.sqrt(len(num_list)))

    matrix = create_matrix(connections)
    print(matrix)

    coord_0 = np.zeros_like(coord_f)

    for i in range(L):
        for j in range(L):
            for point in range(1, 4):
                if matrix[i, j] == str(point):
                    coord_0[point - 1][0] = i
                    coord_0[point - 1][1] = j

    for i in range(L):
        for j in range(L):
            for point in range(1, 4):
                if matrix[i, j] == str(goal):
                    goal_i = i
                    goal_j = j

    print(f"coord_f: {coord_f}, coord_0: {coord_0}")
    row_f = coord_f[:, 0]
    row_0 = coord_0[:, 0]
    col_f = coord_f[:, 1]
    col_0 = coord_0[:, 1]
    ones = np.ones_like(row_0)
    A = np.zeros((3, 3))
    A[:, 0] = ones
    A[:, 1] = row_0
    A[:, 2] = col_0
    print(A.shape)

    sol_row = np.linalg.solve(A, row_f)
    # print(sol_row)
    sol_col = np.linalg.solve(A, col_f)
    # print(sol_col)

    result = (
        np.array([1, goal_i, goal_j]) @ sol_row,
        np.array([1, goal_i, goal_j]) @ sol_col,
    )

    return [int(i) for i in result]


if __name__ == "__main__":
    test_types = [
        "example",
        "input",
    ]

    refs = [
        np.array([[11, 20], [10, 22], [12, 20]]),
        np.array([[47, 30], [29, 59], [56, 35]]),
    ]

    goals = [7, 2026]

    for test_type, ref, goal in zip(test_types, refs, goals):
        print(f"\nInput type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            lines = file.readlines()
            # lines = file.read()

        print("Part 1:", part1(lines))
        print("Part 2:", part2(lines, ref, goal))
