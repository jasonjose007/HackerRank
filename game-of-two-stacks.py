# Game of Two Stacks
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def twoStacks(maxSum, a, b):
    # Greedily take as many elements from stack 'a' as possible without exceeding maxSum
    sum_a = 0
    count_a = 0
    while count_a < len(a) and sum_a + a[count_a] <= maxSum:
        sum_a += a[count_a]
        count_a += 1
        
    max_score = count_a
    sum_b = 0
    
    # Try adding elements from stack 'b' one by one, and remove elements from 'a' if necessary
    for count_b in range(1, len(b) + 1):
        sum_b += b[count_b - 1]
        
        while sum_a + sum_b > maxSum and count_a > 0:
            count_a -= 1
            sum_a -= a[count_a]
            
        if sum_a + sum_b <= maxSum:
            max_score = max(max_score, count_a + count_b)
        else:
            # If even with 0 elements from stack 'a' the sum exceeds maxSum, break
            break
            
    return max_score

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    g = int(data[0])
    idx = 1
    out = []
    for _ in range(g):
        n = int(data[idx])
        m = int(data[idx+1])
        maxSum = int(data[idx+2])
        idx += 3
        
        a = [int(x) for x in data[idx:idx+n]]
        idx += n
        
        b = [int(x) for x in data[idx:idx+m]]
        idx += m
        
        ans = twoStacks(maxSum, a, b)
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()