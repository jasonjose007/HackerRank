# The Coin Change Problem
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys

def getWays(n, c):
    dp = [0] * (n + 1)
    dp[0] = 1
    for coin in c:
        for i in range(coin, n + 1):
            dp[i] += dp[i - coin]
    return dp[n]

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    m = int(input_data[1])
    c = [int(x) for x in input_data[2:2 + m]]
    print(getWays(n, c))

if __name__ == '__main__':
    main()