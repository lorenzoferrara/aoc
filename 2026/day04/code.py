import os

# set the current dir to the script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def is_modulus(line, modulus):
    # check that the modular identity is valid: each letter must = to its following letter+modulus
    L = len(line)
    for ind in range(L - modulus):
        times = L // modulus
        for t in range(times):
            right = ind + (t + 1) * modulus
            if right < L and not (
                (line[ind] == "?") or (line[right] == "?") or (line[ind] == line[right])
            ):
                # print(f"mod:{modulus}, times:{times}, {ind}, {line[ind]}, X")
                return False
    # print(f"mod:{modulus}, times:{times}, {ind}, {line[ind]}, OK")
    return True


def find_modulus(line):
    L = len(line)
    for modulus in range(1, L + 1):
        if is_modulus(line, modulus):
            return modulus

    print(line)
    raise ValueError


def part1(lines):

    total_modulus = 0
    for line in lines:
        line = line.strip("\n")
        n = find_modulus(list(line))
        # print(f"{line}: {n}")
        total_modulus += n

    return total_modulus


def part2(lines):

    lines = [line.strip("\n") for line in lines]
    full_line = "".join(lines)
    return find_modulus(list(full_line))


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
