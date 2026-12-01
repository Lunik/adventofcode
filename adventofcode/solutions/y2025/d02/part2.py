import os
import cProfile
import pstats

from adventofcode.solutions.y2025.d02.part1 import parse


def main():
    result = 0
    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        data = parse(file)
        for r in data:
            for x in range(r[0], r[1] + 1):
                s = str(x)
                for size in range(1, len(s) // 2 + 1):
                    if len(s) % size == 0:
                        if s == s[:size] * (len(s) // size):
                            result += x
                            break

    return result


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
