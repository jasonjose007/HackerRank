# Birthday Cake Candles
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def birthdayCakeCandles(candles):
    max_h = max(candles)
    return candles.count(max_h)

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    candles = [int(x) for x in input_data[1:n+1]]
    print(birthdayCakeCandles(candles))

if __name__ == '__main__':
    main()