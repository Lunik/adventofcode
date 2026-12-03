import os
import cProfile
import pstats
from itertools import combinations

from adventofcode.solutions.y2026.d03.part1 import parse


def count_squares(data):
    points = {
        (x, y)
        for x, row in enumerate(data)
        for y, value in enumerate(row)
        if value == "#"
    }
    squares = set()

    for (x1, y1), (x2, y2) in combinations(points, 2):
        dx = x2 - x1
        dy = y2 - y1
        for rx, ry in ((-dy, dx), (dy, -dx)):
            p3 = (x1 + rx, y1 + ry)
            p4 = (x2 + rx, y2 + ry)
            if p3 in points and p4 in points:
                squares.add(frozenset(((x1, y1), (x2, y2), p3, p4)))

    return len(squares)


def main():
    with open(
        os.path.join(os.path.dirname(__file__), "input.txt"), "r", encoding="UTF-8"
    ) as file:
        data = list(parse(file))

        points = {
            (x, y)
            for x, row in enumerate(data)
            for y, value in enumerate(row)
            if value == "#"
        }
        # Using set to avoid counting the same square multiple times
        squares = set()

        for (x1, y1), (x2, y2) in combinations(points, 2):
            dx = x2 - x1
            dy = y2 - y1

            for rx, ry in ((-dy, dx), (dy, -dx)):
                p3 = (x1 + rx, y1 + ry)
                p4 = (x2 + rx, y2 + ry)

                if p3 in points and p4 in points:
                    squares.add(frozenset(((x1, y1), (x2, y2), p3, p4)))
    
        return len(squares)


if __name__ == "__main__":
    with cProfile.Profile() as pr:
        print(main())

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.print_stats()
