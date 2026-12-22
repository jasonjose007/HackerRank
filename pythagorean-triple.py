# Pythagorean Triple
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    a = int(input_data[0])
    
    if a <= 2:
        print("-1")
        return
    
    if a % 2 != 0:
        b = (a * a - 1) // 2
        c = (a * a + 1) // 2
        print(f"{a} {b} {c}")
    else:
        b = (a * a // 4) - 1
        c = (a * a // 4) + 1
        print(f"{a} {b} {c}")

if __name__ == '__main__':
    solve()