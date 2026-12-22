# Fibonacci Finding (easy)
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def multiply(A, B, MOD):
    C = [
        [(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD],
        [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % MOD]
    ]
    return C

def power(A, n, MOD):
    res = [[1, 0], [0, 1]]
    base = A
    while n > 0:
        if n % 2 == 1:
            res = multiply(res, base, MOD)
        base = multiply(base, base, MOD)
        n //= 2
    return res

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    MOD = 1000000007
    out = []
    
    for _ in range(t):
        a = int(input_data[idx])
        b = int(input_data[idx+1])
        n = int(input_data[idx+2])
        idx += 3
        
        if n == 0:
            out.append(str(a % MOD))
            continue
        if n == 1:
            out.append(str(b % MOD))
            continue
            
        F = [[1, 1], [1, 0]]
        F_n_minus_1 = power(F, n - 1, MOD)
        
        ans = (F_n_minus_1[0][0] * b + F_n_minus_1[0][1] * a) % MOD
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()