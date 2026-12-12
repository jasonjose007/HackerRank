# Breaking the Records
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def breakingRecords(scores):
    min_score = max_score = scores[0]
    min_breaks = max_breaks = 0
    
    for score in scores[1:]:
        if score > max_score:
            max_score = score
            max_breaks += 1
        elif score < min_score:
            min_score = score
            min_breaks += 1
            
    return max_breaks, min_breaks

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    scores = list(map(int, input_data[1:n+1]))
    
    max_b, min_b = breakingRecords(scores)
    print(f"{max_b} {min_b}")

if __name__ == '__main__':
    main()