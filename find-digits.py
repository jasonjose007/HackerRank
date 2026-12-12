# Find Digits
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    t = int(input_data[0])
    results = []

    for i in range(1, t + 1):
        n_str = input_data[i]
        n = int(n_str)
        count = sum(1 for char in n_str if int(char) != 0 and n % int(char) == 0)
        results.append(str(count))

    print("\n".join(results))


if __name__ == "__main__":
    solve()