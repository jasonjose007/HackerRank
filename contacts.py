# Contacts
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    idx = 1
    
    trie = {}
    
    results = []
    
    for _ in range(n):
        op = input_data[idx]
        name = input_data[idx+1]
        idx += 2
        
        if op == 'add':
            curr = trie
            for char in name:
                if char not in curr:
                    curr[char] = {}
                curr = curr[char]
                curr['__count__'] = curr.get('__count__', 0) + 1
        elif op == 'find':
            curr = trie
            found = True
            for char in name:
                if char not in curr:
                    found = False
                    break
                curr = curr[char]
            if found:
                results.append(str(curr.get('__count__', 0)))
            else:
                results.append('0')
                
    sys.stdout.write('\n'.join(results) + '\n')

if __name__ == '__main__':
    solve()