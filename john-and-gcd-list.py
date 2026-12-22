# John and GCD list
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys
import math

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        N = int(data[idx])
        idx += 1
        A = [int(data[idx + i]) for i in range(N)]
        idx += N
        
        B = [0] * (N + 1)
        B[0] = A[0]
        for i in range(1, N):
            B[i] = (A[i-1] * A[i]) // math.gcd(A[i-1], A[i])
        B[N] = A[N-1]
        
        out.append(" ".join(map(str, B)))
        
    print("\n".join(out))

if __name__ == '__main__':
    solve()