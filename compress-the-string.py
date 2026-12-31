# Compress the String! 
# Platform: HackerRank
# Difficulty: Medium
# Topics: Python

from itertools import groupby

def solve():
    s = input().strip()
    result = []
    for key, group in groupby(s):
        count = len(list(group))
        result.append(f"({count}, {key})")
    print(" ".join(result))

if __name__ == '__main__':
    solve()