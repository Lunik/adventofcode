import os
import cProfile
import pstats

from adventofcode.solutions.y2025.d01.part1 import parse


def main():
    initial_position = 50
    count = 0

    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        data = parse(file)
        for direction, value in data:
            if direction == "R":
                count += (initial_position + value) // 100
                initial_position = (initial_position + value) % 100
            else:
                count += (initial_position - 1) // 100 - (
                    initial_position - value - 1
                ) // 100
                initial_position = (initial_position - value) % 100

    return count


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
