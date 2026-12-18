# Handshake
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
    results = []
    for i in range(1, t + 1):
        n = int(data[i])
        # The number of handshakes among n people is n * (n - 1) // 2
        results.append(str(n * (n - 1) // 2))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()