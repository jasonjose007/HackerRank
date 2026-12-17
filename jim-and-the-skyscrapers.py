# Jim and the Skyscrapers
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys
from collections import defaultdict

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    heights = [int(x) for x in input_data[1:n+1]]
    
    stack = []
    counts = defaultdict(int)
    total_routes = 0
    
    for h in heights:
        while stack and stack[-1] < h:
            val = stack.pop()
            counts[val] = 0
        
        stack.append(h)
        total_routes += counts[h]
        counts[h] += 1
        
    print(total_routes * 2)

if __name__ == '__main__':
    solve()