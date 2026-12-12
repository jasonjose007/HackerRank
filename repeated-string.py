# Repeated String
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

def repeatedString(s, n):
    length = len(s)
    full_repeats = n // length
    remainder = n % length
    return full_repeats * s.count('a') + s[:remainder].count('a')

if __name__ == '__main__':
    s = input().strip()
    n = int(input().strip())
    print(repeatedString(s, n))