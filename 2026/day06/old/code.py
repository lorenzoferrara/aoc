import os

# set the current dir to the script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from collections import defaultdict


def dijkstra(connections, start, end, L):

    states = defaultdict(lambda: 1e3)

    states[start] = 0

    to_see = set()
    to_see.add(start)

    while to_see:
        elem = to_see.pop()
        for new_elem in connections[elem]:
            if states[new_elem] > states[elem] + 1:
                states[new_elem] = states[elem] + 1
                to_see.add(new_elem)
    return states[end]


def part1(lines):

    connections = defaultdict(list)

    for line in lines:
        left, right = line.strip("\n").split("-")
        right = right.split(",")
        connections[left].extend(right)
        for r in right:
            connections[r].append(left)

    num_list = [int(key) for key in connections]
    L = len(num_list)

    corners = [key for key, items in connections.items() if len(items) == 2]
    inner_points = [key for key, items in connections.items() if len(items) == 4]

    # find the point equidistant from the four corners
    for ip in inner_points:
        found_distance = None
        valid = True
        for c in corners:
            new_dist = dijkstra(connections, c, ip, L)
            if found_distance is None:
                found_distance = new_dist
            else:
                if found_distance != new_dist:
                    valid = False
                    break
        if valid:
            return ip


def part2(lines, ref):

    return 0


if __name__ == "__main__":
    test_types = [
        "example",
        "input",
    ]

    refs = [[(11, 20), (12, 20), (12, 22)], [(47, 30), (29, 29), (56, 35)]]

    for test_type, ref in zip(test_types, refs):
        print(f"\nInput type: {test_type}")
        with open(test_type + ".txt", "r") as file:
            lines = file.readlines()
            # lines = file.read()

        print("Part 1:", part1(lines))
        print("Part 2:", part2(lines, ref))
