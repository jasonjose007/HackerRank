# Minimum Height Triangle
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys
import math

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    b = int(input_data[0])
    a = int(input_data[1])
    
    # Area of triangle = (b * h) / 2 >= a
    # h >= (2 * a) / b
    # We need the smallest integer height h such that h >= (2 * a) / b
    # Thus, h = ceil((2 * a) / b)
    
    h = math.ceil((2 * a) / b)
    print(h)

if __name__ == '__main__':
    main()