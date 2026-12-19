# Best Divisor
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def digit_sum(n):
    return sum(int(digit) for digit in str(n))

def best_divisor(n):
    best_div = 1
    max_sum = digit_sum(1)
    
    for i in range(2, n + 1):
        if n % i == 0:
            d_sum = digit_sum(i)
            if d_sum > max_sum:
                max_sum = d_sum
                best_div = i
            elif d_sum == max_sum:
                if i < best_div:
                    best_div = i
                    
    return best_div

if __name__ == '__main__':
    n = int(sys.stdin.readline())
    print(best_divisor(n))