# Knapsack
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys

def unboundedKnapsack(k, arr):
    # dp[i] = True if sum i can be formed, False otherwise
    # We can also use bitset / integer bitwise operations for very fast DP
    # Since k <= 2000, bitset is extremely fast in Python
    # dp mask: bit i is 1 if sum i is achievable
    # Initially dp = 1 (representing sum 0 is achievable)
    # For each x in arr:
    #   dp |= (dp << x) | (dp << 2x) ... or since unbounded, dp = dp | (dp << x) repeatedly,
    #   or better:
    #   A standard boolean array dp of size k + 1:
    #   dp[0] = True
    #   for i in range(1, k + 1):
    #       for x in arr:
    #           if i >= x and dp[i - x]:
    #               dp[i] = True
    #               break
    arr = sorted(list(set(x for x in arr if x <= k)))
    if not arr:
        return 0
    if arr[0] == 1:
        return k

    dp = [False] * (k + 1)
    dp[0] = True

    for i in range(1, k + 1):
        for x in arr:
            if x > i:
                break
            if dp[i - x]:
                dp[i] = True
                break

    for i in range(k, -1, -1):
        if dp[i]:
            return i
    return 0

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(input_data[idx])
        k = int(input_data[idx + 1])
        idx += 2
        arr = [int(x) for x in input_data[idx:idx + n]]
        idx += n
        out.append(str(unboundedKnapsack(k, arr)))
    
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()