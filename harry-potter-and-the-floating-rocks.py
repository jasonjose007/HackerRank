# Sumar and the Floating Rocks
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
    
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        x1 = int(data[idx])
        y1 = int(data[idx+1])
        x2 = int(data[idx+2])
        y2 = int(data[idx+3])
        idx += 4
        
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        
        g = math.gcd(dx, dy)
        out.append(str(g - 1))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()