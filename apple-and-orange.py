# Apple and Orange
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    s = int(input_data[0])
    t = int(input_data[1])
    a = int(input_data[2])
    b = int(input_data[3])
    m = int(input_data[4])
    n = int(input_data[5])
    
    idx = 6
    apples = [int(x) for x in input_data[idx:idx+m]]
    idx += m
    oranges = [int(x) for x in input_data[idx:idx+n]]
    
    apple_count = sum(1 for d in apples if s <= a + d <= t)
    orange_count = sum(1 for d in oranges if s <= b + d <= t)
    
    print(apple_count)
    print(orange_count)

if __name__ == '__main__':
    main()