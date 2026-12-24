# Random number generator
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys
import math

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    n = int(data[0])
    idx = 1
    
    out = []
    for _ in range(n):
        A = int(data[idx])
        B = int(data[idx+1])
        C = int(data[idx+2])
        idx += 3
        
        if A > B:
            A, B = B, A
            
        total_area = 2 * A * B
        
        if C <= 0:
            fav_area = 0
        elif C <= A:
            fav_area = C * C
        elif C <= B:
            fav_area = 2 * A * C - A * A
        elif C <= A + B:
            rem = A + B - C
            fav_area = total_area - rem * rem
        else:
            fav_area = total_area
            
        g = math.gcd(fav_area, total_area)
        num = fav_area // g
        den = total_area // g
        out.append(f"{num}/{den}")
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()