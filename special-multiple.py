# Special Multiple
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys
from collections import deque

def solve():
    # Precompute or use BFS for each query. Since N <= 500, we can precompute answers or solve on the fly.
    # Actually, N is up to 500, and T up to 10^4. Precomputing for all N from 1 to 500 is extremely fast.
    
    ans = {}
    q = deque()
    # Start BFS with '9'
    q.append('9')
    
    while q:
        s = q.popleft()
        val = int(s)
        for n in range(1, 501):
            if n not in ans and val % n == 0:
                ans[n] = s
        if len(ans) == 500:
            break
            
        if len(s) < 100: # Bound length to prevent infinite queue if something goes wrong, though N <= 500 will terminate quickly.
            q.append(s + '0')
            q.append(s + '9')
            
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    T = int(input_data[0])
    out = []
    for i in range(1, T + 1):
        n = int(input_data[i])
        out.append(ans[n])
    print('\n'.join(out))

if __name__ == '__main__':
    solve()