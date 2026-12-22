# Rectangular Game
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
    min_a = float('inf')
    min_b = float('inf')
    
    idx = 1
    for _ in range(n):
        a = int(data[idx])
        b = int(data[idx+1])
        idx += 2
        
        if a < min_a:
            min_a = a
        if b < min_b:
            min_b = b
            
    print(min_a * min_b)

if __name__ == '__main__':
    solve()