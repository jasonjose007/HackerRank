# A Chocolate Fiesta
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    n = int(data[0])
    a = [int(x) for x in data[1:]]
    
    evens = 0
    odds = 0
    
    for x in a:
        if x % 2 == 0:
            evens += 1
        else:
            odds += 1
            
    MOD = 10**9 + 7
    
    # Any subset of even numbers can be chosen, total 2^evens subsets including empty set.
    # If odds > 0, we can choose any even subset combined with any even number of odd numbers.
    # Specifically, the number of subsets with even sum from the odd numbers is 2^(odds - 1).
    # Total valid subsets (including empty set) = 2^evens * 2^(max(0, odds - 1)).
    # Since we need NON-EMPTY subsets, we subtract 1.
    
    if odds == 0:
        ans = pow(2, evens, MOD) - 1
    else:
        ans = (pow(2, evens, MOD) * pow(2, odds - 1, MOD)) % MOD - 1
        
    print((ans + MOD) % MOD)

if __name__ == '__main__':
    solve()