# nCr table
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    queries = [int(x) for x in input_data[1:T+1]]
    
    max_n = max(queries) if queries else 0
    MOD = 10**9
    
    C = [[0] * (max_n + 1) for _ in range(max_n + 1)]
    
    for i in range(max_n + 1):
        C[i][0] = 1
        for j in range(1, i + 1):
            C[i][j] = (C[i-1][j-1] + C[i-1][j]) % MOD
            
    out = []
    for n in queries:
        row = [str(C[n][r]) for r in range(n + 1)]
        out.append(" ".join(row))
        
    print("\n".join(out))

if __name__ == '__main__':
    solve()