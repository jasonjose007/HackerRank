# Easy math
# Platform: HackerRank
# Difficulty: Medium
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    results = []
    
    for i in range(1, T + 1):
        X = int(input_data[i])
        
        # We need X * Y = 4...40...0
        # Let $S = 4 \dots 4 0 \dots 0$ with $a$ fours and $b$ zeros.
        # $S = \frac{4}{9} (10^a - 1) \cdot 10^b = \frac{4 \cdot (10^a - 1) \cdot 10^b}{9}$
        # We want $X$ to divide $S$, which means $9X$ must divide $4(10^a - 1)10^b$.
        # Since $10^b$ only has factors of 2 and 5, let's factor out gcd(X, 10^b).
        # Actually, since $X \le 10^5$, we can search over $a$ from 1 to $9X$.
        # Wait, $X \cdot Y = S$. Since $S$ is a multiple of $X$, and $X \le 10^5$, 
        # we can just iterate over possible values of $a$ (number of 4s).
        # Specifically, $4 \times \frac{10^a - 1}{9} \times 10^b$ is a multiple of $X$.
        # $\implies 9 \cdot X$ divides $4 \cdot (10^a - 1) \cdot 10^b$.
        
        # Let's simplify: $X$ divides $4 \cdot (10^a - 1) \cdot 10^b / 9$.
        # Notice that $X$ is given, $X \le 10^5$.
        # We can just iterate $a$ from 1 up to $X$ (or $9X$), because $10^a \pmod{9X}$ is periodic with period at most $9X$.
        # Even better, $9X$ can be up to $9 \times 10^5$.
        # We can precompute or just search. Since $T \le 10^3$, an $O(X)$ search per test case might be too slow if $T \times X \approx 10^8$.
        # Wait, we can optimize the search for $a$.
        # $4 \cdot (10^a - 1) \cdot 10^b$ must be a multiple of $9X$.
        # Let $K = 9X / \gcd(9X, 4)$. Then $K$ must divide $(10^a - 1) \cdot 10^b$.
        # Since $10^b$ can supply factors of 2 and 5, let's write $K = 2^p 5^q \cdot m$, where $\gcd(m, 10) = 1$.
        # Then $m$ must divide $10^a - 1$. This means $10^a \equiv 1 \pmod m$.
        # The smallest such $a$ is the order of 10 modulo $m$, which divides $\phi(m)$.
        # Also $b$ must be large enough so that $2^p 5^q$ divides $10^b \cdot (\text{something})$. 
        # Actually, $10^b$ can cancel the powers of 2 and 5 in $K$.
        # Specifically, we need $10^b \ge 2^p 5^q$, so $b = \max(p, q)$.
        # Once $b = \max(p, q)$, $10^b$ is a multiple of $2^p 5^q$.
        # Then the remaining part $m$ must divide $10^a - 1$, so we find the multiplicative order $a$ of $10 \pmod m$.
        # Wait, is $b$ always just $\max(p, q)$? 
        # Let's check: $K = 9X / \gcd(9X, 4)$.
        # $9X$ has the same prime factors as $X$ (plus 3, if not already present).
        # Let $9X = 2^p 5^q \cdot m'$ where $\gcd(m', 10) = 1$.
        # We need $9X$ to divide $4 \cdot (10^a - 1) \cdot 10^b$.
        # Since $\gcd(9X, 4)$ divides 4, we can divide both sides by $\gcd(9X, 4)$.
        # Let $X' = 9X / \gcd(9X, 4) = 2^{p'} 5^{q'} m$.
        # We need $X'$ to divide $(10^a - 1) \cdot 10^b$.
        # This requires $10^b$ to be a multiple of $2^{p'} 5^{q'}$, so $b \ge \max(p', q')$. To minimize $2a+b$, we should pick the smallest valid $b$ and $a$.
        # Wait, can we just take $b = \max(p', q')$?
        # Then $10^b$ is a multiple of $2^{p'} 5^{q'}$.
        # Then we need $m$ to divide $(10^a - 1) \cdot 10^b$. Since $\gcd(m, 10) = 1$, $\gcd(m, 10^b) = 1$, so $m$ must divide $10^a - 1$.
        # Thus $a$ is the order of $10 \pmod m$.
        # Is this always minimal? $b$ is forced to be at least $\max(p', q')$ because $X'$ has those factors of 2 and 5 and $10^a - 1$ is coprime to 10.
        # So $b = \max(p', q')$ is indeed the minimum possible $b$.
        # And $a$ must be a multiple of the order of $10 \pmod m$. To minimize $2a + b$, since $b$ is fixed, we must choose the smallest $a$, which is the order of $10 \pmod m$ itself!
        
        from math import gcd
        
        # Let's trace carefully:
        # Number is S = (4/9) * (10^a - 1) * 10^b = (4 * (10^a - 1) * 10^b) / 9
        # We want X divides S <=> 9X divides 4 * (10^a - 1) * 10^b
        # <=> (9X / gcd(9X, 4)) divides ((4 / gcd(9X, 4)) * (10^a - 1) * 10^b)
        # Let L = 9X // gcd(9X, 4).
        # Note that gcd(L, 4 / gcd(9X, 4)) = 1.
        # So L must divide (10^a - 1) * 10^b.
        
        L = (9 * X) // gcd(9 * X, 4)
        
        # Factor out powers of 2 and 5 from L
        p = 0
        temp = L
        while temp % 2 == 0:
            p += 1
            temp //= 2
        q = 0
        while temp % 5 == 0:
            q += 1
            temp //= 5
        m = temp
        
        b = max(p, q)
        
        # Now we need m to divide 10^a - 1.
        # If m == 1, order is 1. Otherwise, find the multiplicative order of 10 modulo m.
        if m == 1:
            a = 1
        else:
            # Find order of 10 mod m
            # Since m is coprime to 10, order divides phi(m), but we can just loop or use factorizations of phi(m).
            # Since X <= 10^5, m <= 9X <= 900,000, but actually m divides 9X and is coprime to 10.
            # A simple loop for order might TLE if order is large, but for these numbers, order is typically small or we can find it fast.
            # Wait, let's write a safe order-finding function.
            curr = 10 % m
            a = 1
            while curr != 1:
                curr = (curr * 10) % m
                a += 1
                
        results.append(str(2 * a + b))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()