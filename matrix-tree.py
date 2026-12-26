# Matrix Tree
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    n = int(data[0])
    w = [0] + [int(x) for x in data[1:n+1]]
    
    adj = [[] for _ in range(n + 1)]
    idx = n + 1
    for _ in range(n - 1):
        u = int(data[idx])
        v = int(data[idx+1])
        idx += 2
        adj[u].append(v)
        adj[v].append(u)
        
    MOD = 1000000007
    
    parent = [0] * (n + 1)
    visited = [False] * (n + 1)
    
    queue = [1]
    visited[1] = True
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                parent[v] = u
                queue.append(v)
                
    ans = 1
    for i in range(1, n + 1):
        p = parent[i]
        val = w[i] if p == 0 else (w[i] - w[p])
        ans = (ans * (val % MOD)) % MOD
        
    print(ans % MOD)

if __name__ == '__main__':
    solve()