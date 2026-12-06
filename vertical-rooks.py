# Vertical Rooks
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    iterator = iter(input_data)
    T = int(next(iterator))

    out = []
    for _ in range(T):
        N = int(next(iterator))
        p1 = [int(next(iterator)) for _ in range(N)]
        p2 = [int(next(iterator)) for _ in range(N)]

        xor_sum = 0
        for i in range(N):
            gap = abs(p1[i] - p2[i]) - 1
            xor_sum ^= gap

        if xor_sum != 0:
            out.append("player-2")
        else:
            out.append("player-1")

    print("\n".join(out))


if __name__ == "__main__":
    solve()