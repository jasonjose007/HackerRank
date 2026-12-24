# Binomial Coefficients
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    out = []
    
    idx = 1
    for _ in range(t):
        n = int(input_data[idx])
        p = int(input_data[idx+1])
        idx += 2
        
        # Lucas' Theorem: C(n, k) % p != 0 iff each base-p digit of k is <= corresponding base-p digit of n.
        # If any digit of k is strictly greater than the corresponding digit of n, C(n, k) % p == 0.
        # Total number of k from 0 to n is n + 1.
        # The number of k such that C(n, k) % p != 0 is the product of (d_i + 1), 
        # where d_i are the digits of n in base p.
        # Thus, the number of k such that C(n, k) % p == 0 is (n + 1) - prod(d_i + 1).
        
        temp = n
        non_zero_count = 1
        while temp > 0:
            digit = temp % p
            non_zero_count *= (digit + 1)
            temp //= p
            
        ans = (n + 1) - non_zero_count
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()