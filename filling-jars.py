# Filling Jars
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
    m = int(data[1])
    
    total_candies = 0
    idx = 2
    for _ in range(m):
        start = int(data[idx])
        end = int(data[idx+1])
        val = int(data[idx+2])
        idx += 3
        total_candies += (end - start + 1) * val
        
    print(total_candies // n)

if __name__ == '__main__':
    solve()