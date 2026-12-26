# Prime Sum
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    T = int(input_data[0])
    idx = 1
    out = []
    
    for _ in range(T):
        N = int(input_data[idx])
        K = int(input_data[idx+1])
        idx += 2
        
        if K == 1:
            if N <= 1:
                out.append("No")
            else:
                # Miller-Rabin primality test for large N
                if is_prime(N):
                    out.append("Yes")
                else:
                    out.append("No")
        elif K == 2:
            if N < 4:
                out.append("No")
            elif N % 2 == 0:
                out.append("Yes")
            else:
                # Goldbach's conjecture holds for all N <= 4 * 10^18, so if N is odd,
                # it's sum of 2 primes iff N-2 is prime.
                if is_prime(N - 2):
                    out.append("Yes")
                else:
                    out.append("No")
        else: # K >= 3
            # By Vinogradov's theorem (and extensions), any even number >= 2K can be written as sum of 2K primes,
            # and any odd number >= 2K+1 can be written as sum of 2K+1 primes.
            # Thus, we need N >= 2K, and if K is large, N must be at least K times 2 (since smallest prime is 2).
            # Wait, smallest prime is 2, so min sum for K primes is 2K.
            # Also, parity must match: N and K must have the same parity? No, primes can be 2 (even) or odd.
            # Wait! 2 is prime. So we can add/subtract 2 as many times as needed to adjust parity.
            # Thus, for K >= 3:
            # We can form any even N >= 2K using K primes (e.g. all 2s, or adjust).
            # We can form any odd N >= 2K using K primes (e.g., one 3 and rest 2s, so min is 3 + 2(K-1) = 2K+1).
            # Wait, for K >= 3, every even N >= 2K is possible. Every odd N >= 2K+1 is possible.
            # Let's double check:
            # Min sum for K primes is 2K (all 2s).
            # If N < 2K, impossible.
            # If N >= 2K:
            # If K >= 3, can we always do it?
            # Even N >= 2K: use K-2 twos and one prime of value N - 2(K-2). Since N >= 2K, N - 2K + 4 >= 4, and it's even.
            # By Goldbach, any even >= 4 is sum of 2 primes. So we can replace the last two 2s with those 2 primes. Total K primes.
            # Odd N >= 2K+1: use K-1 twos and one prime N - 2(K-1). Since N >= 2K+1, N - 2K + 2 >= 3, and it's odd.
            # By weak Goldbach (or just properties), any odd >= 3 can be... wait, N - 2(K-1) is a single number, it needs to be prime.
            # Is every odd number >= 3 prime? No!
            # Ah. For K >= 3:
            # If N is even, N >= 2K: can we write N as sum of K primes?
            # Yes, because N = 2 + 2 + ... + (N - 2(K-1)). We need N - 2(K-1) to be prime.
            # Since N is even and K >= 3, N - 2(K-1) is even?
            # Wait. N is even, 2(K-1) is even, so N - 2(K-1) is even.
            # An even number greater than 2 cannot be prime (except 2).
            # So N - 2(K-1) would have to be 2, which means N = 2K. If N = 2K, it's K twos (all primes).
            # If N > 2K and even, N - 2(K-1) is an even number > 2, so it's NOT prime.
            # So we can't just use one large number.
            # Let's use the property:
            # Any even N >= 2K:
            # If K is even, N can be divided into K/2 primes?
            # Actually, standard theorem:
            # For K = 2: even >= 4 (Goldbach).
            # For K >= 3:
            # - If N is even, min is 2K. Can we do it for all even N >= 2K?
            # Yes, because any even N >= 2K can be written as 2 + 2 + ... + (N - 2K + 4) - wait,
            # Even N >= 2K can be written as (K-2) twos + P1 + P2, where P1 + P2 = N - 2K + 4.
            # Since N >= 2K, N - 2K + 4 >= 4 and is even. By Goldbach, it's the sum of 2 primes!
            # So for K >= 3, ANY even N >= 2K is possible.
            # - If N is odd, min is 2K (if 2 can be used? No, sum of K primes where K >= 3. If all are 2, sum is even. So sum of K primes can be odd only if odd number of them are odd, or at least one is odd).
            # Actually, min odd sum for K primes: one 3 and (K-1) twos, so 3 + 2(K-1) = 2K + 1.
            # Can any odd N >= 2K+1 be written as sum of K primes?
            # N - 2(K-2) is odd and >= 5. By Vinogradov's theorem (or simpler, any odd >= 5 is sum of 3 primes, or we can use 2s and a sum of 3 primes).
            # In general, for K >= 3:
            # - If N < 2K: No
            # - If N is even: Yes (since N >= 2K and K >= 3, can always be split into K primes).
            # - If N is odd:
            #   - If N < 2K + 1: No
            #   - If N >= 2K + 1: Yes.
            
            if N < 2 * K:
                out.append("No")
            else:
                if N % 2 == 0:
                    out.append("Yes")
                else:
                    if N >= 2 * K + 1:
                        out.append("Yes")
                    else:
                        out.append("No")
                        
    print('\n'.join(out))

def is_prime(n):
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False
    
    # Miller-Rabin
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
        
    for a in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if n <= a:
            break
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

if __name__ == '__main__':
    solve()