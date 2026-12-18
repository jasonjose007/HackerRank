# Possible Path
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
        a = int(data[idx])
        b = int(data[idx+1])
        c = int(data[idx+2])
        d = int(data[idx+3])
        idx += 4
        
        # Using Euclidean algorithm to find the GCD of (a, b) and (c, d)
        while a > 0 and b > 0:
            if a > b:
                a %= b
            else:
                b %= a
        gcd1 = a + b
        
        while c > 0 and d > 0:
            if c > d:
                c %= d
            else:
                d %= c
        gcd2 = c + d
        
        if gcd1 == gcd2:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()