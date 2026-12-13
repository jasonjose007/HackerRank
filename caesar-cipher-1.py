# Caesar Cipher
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

import sys

def caesarCipher(s, k):
    k = k % 26
    res = []
    for char in s:
        if 'a' <= char <= 'z':
            new_char = chr((ord(char) - ord('a') + k) % 26 + ord('a'))
            res.append(new_char)
        elif 'A' <= char <= 'Z':
            new_char = chr((ord(char) - ord('A') + k) % 26 + ord('A'))
            res.append(new_char)
        else:
            res.append(char)
    return ''.join(res)

if __name__ == '__main__':
    input_data = sys.stdin.read().splitlines()
    if len(input_data) >= 3:
        n = int(input_data[0])
        s = input_data[1]
        k = int(input_data[2])
        print(caesarCipher(s, k))
    elif len(input_data) == 2:
        n = int(input_data[0])
        s = input_data[1]
        k = 0
        print(caesarCipher(s, k))