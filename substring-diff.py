# Substring Diff
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys
from itertools import compress, count
from operator import ne, sub


def substring_diff(k, s1, s2):
    n1 = len(s1)
    n2 = len(s2)
    ans = 0
    k1 = k + 1
    k2 = k + 2

    m = min(n1, n2)
    mi = [-1, *compress(count(), map(ne, s1, s2)), m]
    if len(mi) <= k2:
        return m
    cur = max(map(sub, mi[k1:], mi)) - 1
    if cur > ans:
        ans = cur

    limit = n1 if n1 > n2 else n2
    for d in range(1, limit):
        m1 = n1 - d
        if m1 > n2:
            m1 = n2
        m2 = n2 - d
        if m2 > n1:
            m2 = n1

        if m1 <= ans and m2 <= ans:
            break

        if m1 > ans:
            mi = [-1, *compress(count(), map(ne, s1[d:], s2)), m1]
            if len(mi) <= k2:
                ans = m1
            else:
                cur = max(map(sub, mi[k1:], mi)) - 1
                if cur > ans:
                    ans = cur

        if m2 > ans:
            mi = [-1, *compress(count(), map(ne, s1, s2[d:])), m2]
            if len(mi) <= k2:
                ans = m2
            else:
                cur = max(map(sub, mi[k1:], mi)) - 1
                if cur > ans:
                    ans = cur

    return ans


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        k = int(data[idx])
        s1 = data[idx + 1]
        s2 = data[idx + 2]
        idx += 3
        out.append(str(substring_diff(k, s1, s2)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()