import os
import cProfile
import pstats


def parse(file):
    for line in file:
        l = line.strip("\n")
        yield l[0], int(l[1:])


def main():
    initial_position = 50
    factors = {"L": -1, "R": 1}
    count = 0

    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        data = parse(file)
        for direction, value in data:
            initial_position = (initial_position + (factors[direction] * value)) % 100
            if initial_position == 0:
                count += 1

    return count


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
