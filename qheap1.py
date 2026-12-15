# QHEAP1
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

import sys
import heapq

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    Q = int(data[0])
    idx = 1
    
    min_heap = []
    to_delete = {}
    
    out = []
    
    for _ in range(Q):
        query_type = data[idx]
        if query_type == '1':
            val = int(data[idx+1])
            idx += 2
            heapq.heappush(min_heap, val)
        elif query_type == '2':
            val = int(data[idx+1])
            idx += 2
            to_delete[val] = to_delete.get(val, 0) + 1
        else:
            idx += 1
            while min_heap and min_heap[0] in to_delete:
                val = min_heap[0]
                to_delete[val] -= 1
                if to_delete[val] == 0:
                    del to_delete[val]
                heapq.heappop(min_heap)
            if min_heap:
                out.append(str(min_heap[0]))
                
    print('\n'.join(out))

if __name__ == '__main__':
    solve()