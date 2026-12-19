# Sherlock and GCD
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys
from math import gcd
from functools import reduce

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        arr = [int(x) for x in data[idx:idx+n]]
        idx += n
        
        g = reduce(gcd, arr)
        if g == 1:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()