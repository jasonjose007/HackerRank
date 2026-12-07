# Travel around the world
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    C = int(input_data[1])

    a = [int(x) for x in input_data[2 : N + 2]]
    b = [int(x) for x in input_data[N + 2 : 2 * N + 2]]

    # Cap available fuel at each city to car's capacity C
    for i in range(N):
        if a[i] > C:
            a[i] = C

    req = 0
    ans_req = [0] * N

    # Iterate backwards through 2*N steps to handle the circular array
    for step in range(2 * N - 1, -1, -1):
        i = step % N
        if req == float("inf"):
            pass
        elif req + b[i] > C:
            req = float("inf")
        else:
            req = max(0, req + b[i] - a[i])

        if step < N:
            ans_req[i] = req

    # Count cities where required starting fuel is 0
    ans = sum(1 for r in ans_req if r == 0)
    print(ans)


if __name__ == "__main__":
    solve()