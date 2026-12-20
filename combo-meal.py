# Combo Meal
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    out = []
    for _ in range(t):
        burger = int(input_data[idx])
        soda = int(input_data[idx+1])
        combo = int(input_data[idx+2])
        idx += 3
        
        profit_val = burger + soda - combo
        out.append(str(profit_val))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()