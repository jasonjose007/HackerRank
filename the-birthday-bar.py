# Subarray Division
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    s = [int(x) for x in input_data[1:n+1]]
    d = int(input_data[n+1])
    m = int(input_data[n+2])
    
    if m > n:
        print(0)
        return
        
    current_sum = sum(s[:m])
    count = 1 if current_sum == d else 0
    
    for i in range(m, n):
        current_sum += s[i] - s[i - m]
        if current_sum == d:
            count += 1
            
    print(count)

if __name__ == '__main__':
    solve()