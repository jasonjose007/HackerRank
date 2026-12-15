# Maximum Element
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

import sys

def solve():
    input = sys.stdin.read
    data = input().splitlines()
    
    if not data:
        return
        
    n = int(data[0])
    
    stack = []
    max_stack = []
    res = []
    
    for i in range(1, n + 1):
        query = data[i]
        if query[0] == '1':
            x = int(query[2:])
            stack.append(x)
            if not max_stack or x >= max_stack[-1]:
                max_stack.append(x)
        elif query[0] == '2':
            if stack:
                popped = stack.pop()
                if popped == max_stack[-1]:
                    max_stack.pop()
        elif query[0] == '3':
            if max_stack:
                res.append(str(max_stack[-1]))
                
    print('\n'.join(res))

if __name__ == '__main__':
    solve()