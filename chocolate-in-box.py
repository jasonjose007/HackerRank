# Chocolate in Box
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    a = [int(x) for x in input_data[1 : n + 1]]

    s = 0
    for x in a:
        s ^= x

    if s == 0:
        print(0)
        return

    msb = 1 << (s.bit_length() - 1)
    ans = sum(1 for x in a if x & msb)
    print(ans)


if __name__ == "__main__":
    main()