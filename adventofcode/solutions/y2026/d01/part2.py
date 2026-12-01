import os
import cProfile
import pstats
import math

from collections import Counter

from adventofcode.solutions.y2026.d01.part1 import parse


def main():
    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        data = parse(file)
        occurrences = Counter(data)

    return math.prod([idem[0] for idem in occurrences.most_common()[-3:]])


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
