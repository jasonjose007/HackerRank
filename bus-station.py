# Bus Station
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    n = int(data[0])
    groups = [int(x) for x in data[1:n+1]]

    total_sum = sum(groups)
    
    # Find all divisors of total_sum that are >= max(groups)
    max_group = max(groups)
    divisors = []
    
    i = 1
    while i * i <= total_sum:
        if total_sum % i == 0:
            if i >= max_group:
                divisors.append(i)
            other = total_sum // i
            if other != i and other >= max_group:
                divisors.append(other)
        i += 1
        
    divisors.sort()
    
    valid_sizes = []
    
    for cap in divisors:
        current_sum = 0
        possible = True
        for g in groups:
            current_sum += g
            if current_sum == cap:
                current_sum = 0
            elif current_sum > cap:
                possible = False
                break
        if possible:
            valid_sizes.append(str(cap))
            
    print(" ".join(valid_sizes))

if __name__ == '__main__':
    solve()