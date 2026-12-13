# Mars Exploration
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def marsExploration(s):
    count = 0
    for i in range(len(s)):
        expected = 'S' if i % 3 != 1 else 'O'
        if s[i] != expected:
            count += 1
    return count

if __name__ == '__main__':
    s = sys.stdin.readline().strip()
    if s:
        result = marsExploration(s)
        print(result)