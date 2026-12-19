# Cutting Paper Squares
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    m = int(input_data[1])
    
    # Total squares to make is n * m.
    # Each cut increases the number of pieces by 1.
    # We start with 1 piece of paper of size n x m.
    # We need n * m pieces.
    # So we need (n * m - 1) cuts in total.
    
    print(n * m - 1)

if __name__ == '__main__':
    solve()