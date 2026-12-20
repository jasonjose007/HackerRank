# Halloween party
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    for i in range(1, t + 1):
        n = int(input_data[i])
        h = n // 2
        v = n - h
        print(h * v)

if __name__ == '__main__':
    solve()