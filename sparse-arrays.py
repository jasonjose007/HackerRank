# Sparse Arrays
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys
from collections import Counter

def solve():
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return

    n = int(data[0])
    strings = data[1:n+1]
    
    q_idx = n + 1
    q = int(data[q_idx])
    queries = data[q_idx + 1: q_idx + 1 + q]
    
    counts = Counter(strings)
    
    results = [str(counts[query]) for query in queries]
    
    print('\n'.join(results))

if __name__ == '__main__':
    solve()