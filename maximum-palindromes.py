# Maximum Palindromes
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    s = input_data[0]
    q = int(input_data[1])

    MOD = 10**9 + 7
    n = len(s)

    # Precompute factorials and inverse factorials
    fact = [1] * (n + 1)
    inv_fact = [1] * (n + 1)

    for i in range(1, n + 1):
        fact[i] = (fact[i - 1] * i) % MOD

    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n - 1, -1, -1):
        inv_fact[i] = (inv_fact[i + 1] * (i + 1)) % MOD

    # Precompute prefix counts for each character
    pref = [[0] * 26 for _ in range(n + 1)]
    for i, ch in enumerate(s):
        c_idx = ord(ch) - 97
        for j in range(26):
            pref[i + 1][j] = pref[i][j]
        pref[i + 1][c_idx] += 1

    # Process queries
    idx = 2
    out = []
    for _ in range(q):
        l = int(input_data[idx])
        r = int(input_data[idx + 1])
        idx += 2

        odd_count = 0
        pair_sum = 0
        denom = 1

        for j in range(26):
            cnt = pref[r][j] - pref[l - 1][j]
            pairs = cnt // 2
            pair_sum += pairs
            if cnt % 2 == 1:
                odd_count += 1
            if pairs > 1:
                denom = (denom * inv_fact[pairs]) % MOD

        ans = fact[pair_sum] * denom % MOD
        if odd_count > 0:
            ans = (ans * odd_count) % MOD

        out.append(str(ans))

    print('\n'.join(out))

if __name__ == '__main__':
    solve()