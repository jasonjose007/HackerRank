# Sherlock and Divisors
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    results = []
    
    for i in range(1, t + 1):
        n = int(input_data[i])
        count = 0
        d = 1
        while d * d <= n:
            if n % d == 0:
                if d % 2 == 0:
                    count += 1
                other = n // d
                if other != d and other % 2 == 0:
                    count += 1
            d += 1
        results.append(str(count))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()