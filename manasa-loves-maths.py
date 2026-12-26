# Manasa loves Maths
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    for i in range(1, t + 1):
        n_str = data[i]
        
        if len(n_str) == 1:
            if int(n_str) % 8 == 0:
                results.append("YES")
            else:
                results.append("NO")
            continue
            
        if len(n_str) == 2:
            s1 = int(n_str)
            s2 = int(n_str[1] + n_str[0])
            if s1 % 8 == 0 or s2 % 8 == 0:
                results.append("YES")
            else:
                results.append("NO")
            continue
            
        from collections import Counter
        count = Counter(n_str)
        
        possible = False
        for num in range(0, 1000, 8):
            num_str = f"{num:03d}"
            num_count = Counter(num_str)
            
            valid = True
            for digit, freq in num_count.items():
                if count[digit] < freq:
                    valid = False
                    break
            
            if valid:
                rem_count = count.copy()
                for digit, freq in num_count.items():
                    rem_count[digit] -= freq
                
                total_rem = sum(rem_count.values())
                if total_rem > 0 or num_str[0] != '0':
                    possible = True
                    break
                    
        if possible:
            results.append("YES")
        else:
            results.append("NO")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()