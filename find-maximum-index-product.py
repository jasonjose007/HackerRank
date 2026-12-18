# Find Maximum Index Product
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    a = [int(x) for x in input_data[1:]]

    left = [0] * n
    right = [0] * n
    
    stack = []
    for i in range(n):
        while stack and a[stack[-1]] <= a[i]:
            stack.pop()
        if stack:
            left[i] = stack[-1] + 1
        else:
            left[i] = 0
        stack.append(i)

    stack = []
    for i in range(n - 1, -1, -1):
        while stack and a[stack[-1]] <= a[i]:
            stack.pop()
        if stack:
            right[i] = stack[-1] + 1
        else:
            right[i] = 0
        stack.append(i)

    max_prod = 0
    for i in range(n):
        prod = left[i] * right[i]
        if prod > max_prod:
            max_prod = prod

    print(max_prod)

if __name__ == '__main__':
    solve()