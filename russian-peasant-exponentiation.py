# Russian Peasant Exponentiation
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    q = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(q):
        a = int(input_data[idx])
        b = int(input_data[idx+1])
        n = int(input_data[idx+2])
        mod = int(input_data[idx+3])
        idx += 4
        
        res_r = 1
        res_i = 0
        
        cur_r = a
        cur_i = b
        
        while n > 0:
            if n & 1:
                nr = (res_r * cur_r - res_i * cur_i) % mod
                ni = (res_r * cur_i + res_i * cur_r) % mod
                res_r, res_i = nr, ni
            
            nr = (cur_r * cur_r - cur_i * cur_i) % mod
            ni = (2 * cur_r * cur_i) % mod
            cur_r, cur_i = nr, ni
            
            n >>= 1
            
        out.append(f"{res_r} {res_i}")
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()