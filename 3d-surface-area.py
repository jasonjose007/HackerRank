# 3D Surface Area
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    H = int(input_data[0])
    W = int(input_data[1])

    idx = 2
    A = []
    for i in range(H):
        row = []
        for j in range(W):
            row.append(int(input_data[idx]))
            idx += 1
        A.append(row)

    # Top and bottom surface areas
    total_area = 2 * H * W

    # Vertical surface areas
    for i in range(H):
        for j in range(W):
            h = A[i][j]

            # North
            n = A[i - 1][j] if i > 0 else 0
            total_area += max(0, h - n)

            # South
            s = A[i + 1][j] if i < H - 1 else 0
            total_area += max(0, h - s)

            # West
            w = A[i][j - 1] if j > 0 else 0
            total_area += max(0, h - w)

            # East
            e = A[i][j + 1] if j < W - 1 else 0
            total_area += max(0, h - e)

    print(total_area)


if __name__ == "__main__":
    solve()