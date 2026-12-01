import os

# set the current dir to the script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def part1(lines):

    return 0


def part2(lines):

    return 0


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
