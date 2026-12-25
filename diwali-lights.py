# Diwali Lights
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    for i in range(1, t + 1):
        n = int(data[i])
        # Total patterns with N bulbs = 2^N, but we exclude the all-off pattern.
        # So it's (2^N - 1) % 100000.
        ans = (pow(2, n, 100000) - 1 + 100000) % 100000
        results.append(str(ans))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()