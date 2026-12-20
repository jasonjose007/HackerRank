# Euler's Criterion
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(t):
        if idx >= len(input_data):
            break
        a = int(input_data[idx])
        m = int(input_data[idx+1])
        idx += 2
        
        if a % m == 0:
            out.append("YES")
            continue
            
        # Euler's Criterion states that for an odd prime m:
        # a is a quadratic residue mod m if and only if a^((m-1)/2) === 1 (mod m).
        # For m = 2, any integer is a quadratic residue.
        if m == 2:
            out.append("YES")
        else:
            res = pow(a, (m - 1) // 2, m)
            if res == 1:
                out.append("YES")
            else:
                out.append("NO")
                
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()