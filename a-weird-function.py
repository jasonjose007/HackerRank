# A Weird Function
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    MAX_J = 1414213
    limit = MAX_J + 2
    
    phi_sieve = list(range(limit + 1))
    for p in range(2, limit + 1):
        if phi_sieve[p] == p:
            for i in range(p, limit + 1, p):
                phi_sieve[i] -= phi_sieve[i] // p
                
    tri = [0] * (MAX_J + 1)
    phi_T = [0] * (MAX_J + 1)
    
    for j in range(1, MAX_J + 1):
        t = j * (j + 1) // 2
        tri[j] = t
        if j % 2 == 0:
            k = j // 2
            phi_T[j] = phi_sieve[k] * phi_sieve[2 * k + 1]
        else:
            k = (j + 1) // 2
            phi_T[j] = phi_sieve[j] * phi_sieve[k]
            
    pref = [0] * (MAX_J + 1)
    curr = 0
    for j in range(1, MAX_J + 1):
        curr += phi_T[j]
        pref[j] = curr
        
    import bisect
    results = []
    for _ in range(T):
        L = int(input_data[idx])
        R = int(input_data[idx+1])
        idx += 2
        
        left_idx = bisect.bisect_left(tri, L, 1, MAX_J)
        right_idx = bisect.bisect_right(tri, R, 1, MAX_J) - 1
        
        if left_idx <= right_idx:
            ans = pref[right_idx] - pref[left_idx - 1]
        else:
            ans = 0
        results.append(str(ans))
        
    print('\n'.join(results))

solve()