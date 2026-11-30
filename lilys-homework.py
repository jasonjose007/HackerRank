# Lily's Homework
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def count_swaps(perm):
    n = len(perm)
    visited = [False] * n
    swaps = 0
    for i in range(n):
        if not visited[i]:
            curr = i
            cycle_len = 0
            while not visited[curr]:
                visited[curr] = True
                curr = perm[curr]
                cycle_len += 1
            if cycle_len > 1:
                swaps += cycle_len - 1
    return swaps


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:n + 1]))
    sorted_indices = sorted(range(n), key=arr.__getitem__)
    ans = min(count_swaps(sorted_indices), count_swaps(sorted_indices[::-1]))
    print(ans)


if __name__ == "__main__":
    main()