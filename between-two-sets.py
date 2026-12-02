# Between Two Sets
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys
import math

def getTotalX(a, b):
    # Compute LCM of array a
    lcm_a = a[0]
    for x in a[1:]:
        lcm_a = (lcm_a * x) // math.gcd(lcm_a, x)
    
    # Compute GCD of array b
    gcd_b = b[0]
    for x in b[1:]:
        gcd_b = math.gcd(gcd_b, x)
    
    # If GCD of b is not divisible by LCM of a, no such number exists
    if gcd_b % lcm_a != 0:
        return 0
    
    # Count multiples of lcm_a that divide gcd_b
    count = 0
    multiple = lcm_a
    while multiple <= gcd_b:
        if gcd_b % multiple == 0:
            count += 1
        multiple += lcm_a
        
    return count

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    m = int(input_data[1])
    a = [int(x) for x in input_data[2:2+n]]
    b = [int(x) for x in input_data[2+n:2+n+m]]
    
    result = getTotalX(a, b)
    print(result)

if __name__ == '__main__':
    main()