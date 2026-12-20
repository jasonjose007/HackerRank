# Leonardo's Prime Factors
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def primeCount(n):
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    product = 1
    count = 0
    for p in primes:
        if product * p <= n:
            product *= p
            count += 1
        else:
            break
    return count

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    q = int(input_data[0])
    results = []
    for i in range(1, q + 1):
        n = int(input_data[i])
        results.append(str(primeCount(n)))
    print('\n'.join(results))

if __name__ == '__main__':
    main()