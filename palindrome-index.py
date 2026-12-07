# Palindrome Index
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def palindromeIndex(s):
    l = 0
    r = len(s) - 1
    
    while l < r:
        if s[l] != s[r]:
            # Try removing character at l
            sub1 = s[l+1:r+1]
            if sub1 == sub1[::-1]:
                return l
            # Try removing character at r
            sub2 = s[l:r]
            if sub2 == sub2[::-1]:
                return r
            return -1
        l += 1
        r -= 1
        
    return -1

def main():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    q = int(data[0])
    results = []
    for i in range(1, q + 1):
        results.append(str(palindromeIndex(data[i])))
        
    print('\n'.join(results))

if __name__ == '__main__':
    main()