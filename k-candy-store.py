# K Candy Store
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    
    max_n = 2000
    mod = 10**9
    
    C = [[0] * (max_n + 1) for _ in range(max_n + 1)]
    for i in range(max_n + 1):
        C[i][0] = 1
        for j in range(1, i + 1):
            C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % mod
            
    idx = 1
    out = []
    for _ in range(T):
        N = int(input_data[idx])
        K = int(input_data[idx+1])
        idx += 2
        
        ans = C[N + K - 1][K] % mod
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()