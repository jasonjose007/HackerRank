# Zig Zag Sequence
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    for _ in range(t):
        n = int(input_data[idx])
        idx += 1
        a = [int(x) for x in input_data[idx:idx + n]]
        idx += n
        
        a.sort()
        mid = n // 2
        res = a[:mid] + a[mid:][::-1]
        print(*(res))

if __name__ == '__main__':
    main()