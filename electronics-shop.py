# Electronics Shop
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def getMoneySpent(keyboards, drives, b):
    max_spent = -1
    for k in keyboards:
        for d in drives:
            total = k + d
            if total <= b and total > max_spent:
                max_spent = total
    return max_spent

if __name__ == '__main__':
    input_data = sys.stdin.read().split()
    if not input_data:
        sys.exit(0)
    
    b = int(input_data[0])
    n = int(input_data[1])
    m = int(input_data[2])
    
    keyboards = [int(x) for x in input_data[3:3+n]]
    drives = [int(x) for x in input_data[3+n:3+n+m]]
    
    money_spent = getMoneySpent(keyboards, drives, b)
    print(money_spent)