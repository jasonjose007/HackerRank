# Number Line Jumps
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def kangaroo(x1, v1, x2, v2):
    if v1 <= v2:
        return "YES" if x1 == x2 else "NO"
    else:
        return "YES" if (x2 - x1) % (v1 - v2) == 0 else "NO"

if __name__ == '__main__':
    input_data = sys.stdin.read().split()
    if not input_data:
        sys.exit()
    x1 = int(input_data[0])
    v1 = int(input_data[1])
    x2 = int(input_data[2])
    v2 = int(input_data[3])

    result = kangaroo(x1, v1, x2, v2)
    print(result)