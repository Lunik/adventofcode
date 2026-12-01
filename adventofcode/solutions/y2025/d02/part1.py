import os
import cProfile
import pstats
import re


def parse(file):
    data = file.read().strip()
    for line in data.split(","):
        yield [int(x) for x in line.split("-")]


def main():
    result = 0
    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        data = parse(file)
        for r in data:
            for x in range(r[0], r[1] + 1):
                s = str(x)
                if len(s) % 2 == 0:
                    if s[len(s) // 2 :] == s[: len(s) // 2]:
                        result += x

    return result


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
