# Balanced Brackets
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def isBalanced(s):
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}
    for char in s:
        if char in mapping.values():
            stack.append(char)
        elif char in mapping.keys():
            if not stack or stack[-1] != mapping[char]:
                return "NO"
            stack.pop()
        else:
            return "NO"
    return "YES" if not stack else "NO"

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    results = []
    for i in range(1, n + 1):
        results.append(isBalanced(input_data[i]))
    print('\n'.join(results))

if __name__ == '__main__':
    main()