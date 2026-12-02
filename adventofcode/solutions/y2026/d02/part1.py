import os
import cProfile
import pstats


def parse(file):
    for line in file:
        yield from list(line.strip("\n"))


def main():
    plan = "roygbv"
    position = 0
    distance = 0

    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        program = parse(file)
        for step in program:
            index = plan.index(step)
            travel = 0
            if index > position:
                travel = index - position
            elif index <= position:
                travel = len(plan) - position + index

            position = (position + travel) % len(plan)
            distance += travel

    return distance


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
