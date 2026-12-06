# New Year Game
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    out = []
    
    for _ in range(T):
        n = int(input_data[idx])
        idx += 1
        
        c1 = 0
        c2 = 0
        for _ in range(n):
            r = int(input_data[idx]) % 3
            idx += 1
            if r == 1:
                c1 += 1
            elif r == 2:
                c2 += 1
        
        if c1 % 2 == 0 and c2 % 2 == 0:
            out.append("Koca")
        else:
            out.append("Balsa")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()