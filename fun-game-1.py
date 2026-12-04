# Fun Game
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    T = int(input_data[0])
    idx = 1
    out = []

    for _ in range(T):
        n = int(input_data[idx])
        idx += 1
        A = [int(x) for x in input_data[idx : idx + n]]
        idx += n
        B = [int(x) for x in input_data[idx : idx + n]]
        idx += n

        items = sorted(zip(A, B), key=lambda x: x[0] + x[1], reverse=True)

        p1_score = 0
        p2_score = 0
        for i, (a, b) in enumerate(items):
            if i % 2 == 0:
                p1_score += a
            else:
                p2_score += b

        if p1_score > p2_score:
            out.append("First")
        elif p2_score > p1_score:
            out.append("Second")
        else:
            out.append("Tie")

    print("\n".join(out))


if __name__ == "__main__":
    solve()