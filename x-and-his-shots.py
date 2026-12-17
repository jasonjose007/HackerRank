# Mr. X and His Shots
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    N = int(data[0])
    M = int(data[1])
    
    idx = 2
    shots_start = []
    shots_end = []
    for _ in range(N):
        shots_start.append(int(data[idx]))
        shots_end.append(int(data[idx+1]))
        idx += 2
        
    players_start = []
    players_end = []
    for _ in range(M):
        players_start.append(int(data[idx]))
        players_end.append(int(data[idx+1]))
        idx += 2
        
    shots_start.sort()
    shots_end.sort()
    
    total_strength = 0
    for i in range(M):
        p_start = players_start[i]
        p_end = players_end[i]
        
        # Count how many shots can be stopped by player i.
        # A shot [s_start, s_end] overlaps with player [p_start, p_end]
        # if and only if s_start <= p_end and s_end >= p_start.
        
        # Number of shots with s_start <= p_end
        import bisect
        count1 = bisect.bisect_right(shots_start, p_end)
        
        # Number of shots with s_end < p_start
        count2 = bisect.bisect_left(shots_end, p_start)
        
        stopped = count1 - count2
        total_strength += stopped
        
    print(total_strength)

if __name__ == '__main__':
    solve()