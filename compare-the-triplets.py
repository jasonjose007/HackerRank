# Compare the Triplets
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if len(input_data) < 6:
        return
    
    a = [int(x) for x in input_data[:3]]
    b = [int(x) for x in input_data[3:6]]
    
    alice_score = 0
    bob_score = 0
    
    for x, y in zip(a, b):
        if x > y:
            alice_score += 1
        elif x < y:
            bob_score += 1
            
    print(alice_score, bob_score)

if __name__ == '__main__':
    solve()