#  Stone Division, Revisited
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    q = int(input_data[0])
    idx = 1
    out = []

    for _ in range(q):
        n = int(input_data[idx])
        m = int(input_data[idx + 1])
        idx += 2

        S = [int(x) for x in input_data[idx : idx + m]]
        idx += m

        S_prime = sorted([x for x in S if x < n and n % x == 0])

        dp = {}
        for x in S_prime:
            max_moves = 0
            for z in S_prime:
                if z >= x:
                    break
                if x % z == 0:
                    moves = 1 + (x // z) * dp[z]
                    if moves > max_moves:
                        max_moves = moves
            dp[x] = max_moves

        ans = 0
        for z in S_prime:
            moves = 1 + (n // z) * dp[z]
            if moves > ans:
                ans = moves

        out.append(str(ans))

    print("\n".join(out))


if __name__ == "__main__":
    solve()