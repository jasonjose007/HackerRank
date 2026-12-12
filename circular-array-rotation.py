# Circular Array Rotation
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    q = int(data[2])
    a = data[3:3 + n]
    queries = data[3 + n:3 + n + q]
    k %= n
    out = [a[(int(m) - k) % n] for m in queries]
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()