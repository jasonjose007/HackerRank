# Find the Point
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    n = int(data[0])
    idx = 1
    out = []
    for _ in range(n):
        px = int(data[idx])
        py = int(data[idx+1])
        qx = int(data[idx+2])
        qy = int(data[idx+3])
        idx += 4
        
        rx = 2 * qx - px
        ry = 2 * qy - py
        out.append(f"{rx} {ry}")
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()