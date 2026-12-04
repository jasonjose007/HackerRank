# Prime Dates
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys
import datetime

def solve():
    tokens = sys.stdin.read().split()
    if not tokens:
        return
    
    one_day = datetime.timedelta(days=1)
    
    for i in range(0, len(tokens), 2):
        if i + 1 >= len(tokens):
            break
        d1_str = tokens[i]
        d2_str = tokens[i+1]
        
        d1 = datetime.datetime.strptime(d1_str, "%d-%m-%Y").date()
        d2 = datetime.datetime.strptime(d2_str, "%d-%m-%Y").date()
        
        cur = d1
        ans = 0
        while cur <= d2:
            x = cur.day * 1000000 + cur.month * 10000 + cur.year
            if x % 4 == 0 or x % 7 == 0:
                ans += 1
            cur += one_day
        print(ans)

if __name__ == '__main__':
    solve()