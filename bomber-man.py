# The Bomberman Game
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def detonate(grid):
    r = len(grid)
    c = len(grid[0])
    res = [["O"] * c for _ in range(r)]
    for i in range(r):
        for j in range(c):
            if grid[i][j] == "O":
                res[i][j] = "."
                if i > 0:
                    res[i - 1][j] = "."
                if i < r - 1:
                    res[i + 1][j] = "."
                if j > 0:
                    res[i][j - 1] = "."
                if j < c - 1:
                    res[i][j + 1] = "."
    return ["".join(row) for row in res]


def bomberMan(n, grid):
    if n == 1:
        return grid
    if n % 2 == 0:
        return ["O" * len(grid[0]) for _ in range(len(grid))]

    grid_after_first = detonate(grid)
    if n % 4 == 3:
        return grid_after_first
    else:  # n % 4 == 1
        return detonate(grid_after_first)


def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    r = int(input_data[0])
    c = int(input_data[1])
    n = int(input_data[2])

    grid = input_data[3 : 3 + r]

    result = bomberMan(n, grid)
    print("\n".join(result))


if __name__ == "__main__":
    main()