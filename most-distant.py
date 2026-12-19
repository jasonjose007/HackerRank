# Most Distant
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys
import math

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    n = int(data[0])
    
    min_x = float('inf')
    max_x = float('-inf')
    min_y = float('inf')
    max_y = float('-inf')
    
    idx = 1
    for _ in range(n):
        x = int(data[idx])
        y = int(data[idx+1])
        idx += 2
        
        if x < min_x: min_x = x
        if x > max_x: max_x = x
        if y < min_y: min_y = y
        if y > max_y: max_y = y
        
    ans = 0.0
    
    # Distance between extreme x (when y=0)
    ans = max(ans, max_x - min_x)
    # Distance between extreme y (when x=0)
    ans = max(ans, max_y - min_y)
    
    # Distance between (min_x, 0) and (0, max_y)
    ans = max(ans, math.hypot(min_x, max_y))
    # Distance between (min_x, 0) and (0, min_y)
    ans = max(ans, math.hypot(min_x, min_y))
    # Distance between (max_x, 0) and (0, max_y)
    ans = max(ans, math.hypot(max_x, max_y))
    # Distance between (max_x, 0) and (0, min_y)
    ans = max(ans, math.hypot(max_x, min_y))
    
    print(f"{ans:.6f}")

if __name__ == '__main__':
    solve()