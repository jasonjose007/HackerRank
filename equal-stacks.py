# Equal Stacks
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

import sys

def equalStacks(h1, h2, h3):
    s1, s2, s3 = sum(h1), sum(h2), sum(h3)
    
    # Use sets for O(1) lookups
    set1 = set()
    curr = 0
    for height in reversed(h1):
        curr += height
        set1.add(curr)
    set1.add(0) # An empty stack has height 0

    set2 = set()
    curr = 0
    for height in reversed(h2):
        curr += height
        set2.add(curr)
    set2.add(0)

    set3 = set()
    curr = 0
    for height in reversed(h3):
        curr += height
        set3.add(curr)
    set3.add(0)

    # Find the maximum height common to all three
    common = set1.intersection(set2, set3)
    return max(common)

if __name__ == '__main__':
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        sys.exit(0)
        
    n1 = int(data[0])
    n2 = int(data[1])
    n3 = int(data[2])
    
    idx = 3
    h1 = [int(x) for x in data[idx:idx+n1]]
    idx += n1
    h2 = [int(x) for x in data[idx:idx+n2]]
    idx += n2
    h3 = [int(x) for x in data[idx:idx+n3]]
    
    result = equalStacks(h1, h2, h3)
    print(result)