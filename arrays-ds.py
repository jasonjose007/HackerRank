# Arrays - DS
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    arr = data[1:n+1]
    print(*(arr[::-1]))

if __name__ == '__main__':
    solve()