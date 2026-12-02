import os
import cProfile
import pstats

from collections import Counter

from adventofcode.solutions.y2026.d02.part1 import parse


def main():
    plan = "roygbv"
    distance = 0
    position = 0

    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        program = parse(file)
        counter = Counter(program)

        previous_index = None
        for i in range(len(plan)):
            index = (len(plan) - i) % len(plan)
            if plan[index] not in counter:
                # This means that the color is not present in the program, so we can skip it
                continue

            travel = 0
            if previous_index is None:
                travel = len(plan) - i
            else:
                if index > previous_index:
                    travel = index - previous_index
                elif index <= previous_index:
                    travel = len(plan) - previous_index + index

            distance += travel + (counter[plan[index]] - 1) * len(plan)
            previous_index = index


    return distance


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
