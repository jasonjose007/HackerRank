# Army Game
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
    
    ans = ((n + 1) // 2) * ((m + 1) // 2)
    print(ans)

if __name__ == '__main__':
    solve()