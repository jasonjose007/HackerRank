# Jesse and Cookies
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

import sys
import heapq

def cookies(k, A):
    heapq.heapify(A)
    operations = 0
    
    while len(A) > 0 and A[0] < k:
        if len(A) < 2:
            return -1
        
        least1 = heapq.heappop(A)
        least2 = heapq.heappop(A)
        
        new_cookie = least1 + 2 * least2
        heapq.heappush(A, new_cookie)
        operations += 1
        
    return operations

if __name__ == '__main__':
    input_data = sys.stdin.read().split()
    if not input_data:
        sys.exit(0)
    
    n = int(input_data[0])
    k = int(input_data[1])
    A = [int(x) for x in input_data[2:]]
    
    result = cookies(k, A)
    print(result)