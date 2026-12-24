# Jim and the Jokes
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    
    values_count = {}
    
    idx = 1
    for _ in range(n):
        if idx >= len(input_data):
            break
        m = int(input_data[idx])
        d = int(input_data[idx+1])
        idx += 2
        
        if m <= 1:
            continue
            
        try:
            s_d = str(d)
            val = int(s_d, m)
            values_count[val] = values_count.get(val, 0) + 1
        except ValueError:
            pass
            
    total_jokes = 0
    for val, count in values_count.items():
        if count > 1:
            total_jokes += count * (count - 1) // 2
            
    print(total_jokes)

if __name__ == '__main__':
    solve()