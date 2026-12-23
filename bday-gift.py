# B'day Gift
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    total = 0
    for i in range(1, n + 1):
        total += int(input_data[i])
    
    expected_value = total / 2.0
    print(f"{expected_value:.1f}")

if __name__ == '__main__':
    solve()