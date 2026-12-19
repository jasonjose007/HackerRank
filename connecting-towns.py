# Connecting Towns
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
    idx = 1
    out = []
    
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        routes = 1
        MOD = 1234567
        for _ in range(n - 1):
            routes = (routes * int(data[idx])) % MOD
            idx += 1
        out.append(str(routes))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()