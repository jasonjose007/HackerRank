# 2D Array - DS
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

import sys

def solve():
    arr = []
    for _ in range(6):
        arr.append(list(map(int, sys.stdin.readline().split())))
    
    max_sum = -float('inf')
    
    for i in range(4):
        for j in range(4):
            current_sum = (
                arr[i][j] + arr[i][j+1] + arr[i][j+2] +
                arr[i+1][j+1] +
                arr[i+2][j] + arr[i+2][j+1] + arr[i+2][j+2]
            )
            if current_sum > max_sum:
                max_sum = current_sum
                
    print(max_sum)

if __name__ == '__main__':
    solve()