# Constructing a Number
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    q = int(data[0])
    idx = 1
    out = []
    
    for _ in range(q):
        n = int(data[idx])
        idx += 1
        total_sum = 0
        for _ in range(n):
            num_str = data[idx]
            idx += 1
            for char in num_str:
                total_sum += int(char)
        
        if total_sum % 3 == 0:
            out.append("Yes")
        else:
            out.append("No")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()