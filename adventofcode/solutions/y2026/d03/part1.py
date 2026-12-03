import os
import cProfile
import pstats


def parse(file):
    for line in file:
        yield list(line.strip("\n"))


def main():
    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        data = list(parse(file))
        result = 0

        # Find squares of every size and at every possible position.
        for size in range(2, min(len(data), len(data[0])) + 1):
            for x in range(len(data) - size + 1):
                for y in range(len(data[0]) - size + 1):
                    # If 4 corners are #
                    if (
                        data[x][y] == "#"
                        and data[x][y + size - 1] == "#"
                        and data[x + size - 1][y] == "#"
                        and data[x + size - 1][y + size - 1] == "#"
                    ):
                        result += 1

    return result


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
