# Simple Array Sum
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    ar = [int(x) for x in input_data[1:n+1]]
    print(sum(ar))

if __name__ == '__main__':
    solve()