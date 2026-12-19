# Maximum Draws
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    for i in range(1, t + 1):
        n = int(data[i])
        print(n + 1)

if __name__ == '__main__':
    solve()