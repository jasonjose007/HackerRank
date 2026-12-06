# Play on benders
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys


def solve():
    readline = sys.stdin.buffer.readline

    line = readline().split()
    while not line:
        line = readline().split()
    n = int(line[0])
    m = int(line[1])

    adj = [[] for _ in range(n + 1)]
    indeg = [0] * (n + 1)

    for _ in range(m):
        line = readline().split()
        while not line:
            line = readline().split()
        u = int(line[0])
        v = int(line[1])
        adj[u].append(v)
        indeg[v] += 1

    topo = [u for u in range(1, n + 1) if indeg[u] == 0]
    idx = 0
    while idx < len(topo):
        u = topo[idx]
        idx += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                topo.append(v)

    g = [0] * (n + 1)
    seen = [0] * (n + 1)
    for u in reversed(topo):
        for v in adj[u]:
            seen[g[v]] = u
        val = 0
        while seen[val] == u:
            val += 1
        g[u] = val

    line = readline().split()
    while not line:
        line = readline().split()
    q = int(line[0])

    out = []
    for _ in range(q):
        line = readline().split()
        while not line:
            line = readline().split()
        line = readline().split()
        while not line:
            line = readline().split()
        xor_sum = 0
        for token in line:
            xor_sum ^= g[int(token)]
        out.append("Bumi" if xor_sum else "Iroh")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()