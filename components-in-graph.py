# Components in a graph
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    n = int(data[0])
    edges = []
    idx = 1
    max_node = 0
    for _ in range(n):
        u = int(data[idx])
        v = int(data[idx+1])
        edges.append((u, v))
        if u > max_node:
            max_node = u
        if v > max_node:
            max_node = v
        idx += 2

    parent = list(range(max_node + 1))
    size = [1] * (max_node + 1)

    def find(i):
        path = []
        while parent[i] != i:
            path.append(i)
            i = parent[i]
        for node in path:
            parent[node] = i
        return i

    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:
            if size[root_i] < size[root_j]:
                root_i, root_j = root_j, root_i
            parent[root_j] = root_i
            size[root_i] += size[root_j]

    for u, v in edges:
        union(u, v)

    min_size = float('inf')
    max_size = 0

    roots_checked = set()
    for i in range(1, max_node + 1):
        r = find(i)
        if r not in roots_checked:
            roots_checked.add(r)
            s = size[r]
            if s > 1:
                if s < min_size:
                    min_size = s
                if s > max_size:
                    max_size = s

    print(f"{min_size} {max_size}")

if __name__ == '__main__':
    solve()