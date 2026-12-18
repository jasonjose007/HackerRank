# Restaurant
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        l = int(data[idx])
        b = int(data[idx+1])
        idx += 2
        
        g = gcd(l, b)
        num_squares = (l // g) * (b // g)
        out.append(str(num_squares))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()