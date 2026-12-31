# Iterables and Iterators
# Platform: HackerRank
# Difficulty: Medium
# Topics: Python

from itertools import combinations

N = int(input())
elements = input().split()
K = int(input())

indices = range(1, N + 1)
target = 'a'

total_combinations = 0
favorable_combinations = 0

for combo in combinations(indices, K):
    total_combinations += 1
    if any(elements[i - 1] == target for i in combo):
        favorable_combinations += 1

probability = favorable_combinations / total_combinations
print(f"{probability:.4f}")