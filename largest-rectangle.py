# Largest Rectangle 
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def largestRectangle(h):
    stack = []
    max_area = 0
    n = len(h)
    
    for i in range(n):
        while stack and h[stack[-1]] > h[i]:
            height = h[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
        
    while stack:
        height = h[stack.pop()]
        width = n if not stack else n - stack[-1] - 1
        max_area = max(max_area, height * width)
        
    return max_area

if __name__ == '__main__':
    input = sys.stdin.read
    data = input().split()
    if data:
        n = int(data[0])
        h = list(map(int, data[1:]))
        print(largestRectangle(h))