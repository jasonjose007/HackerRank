# Castle on the Grid
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys
from collections import deque

def minimumMoves(grid, startX, startY, goalX, goalY):
    n = len(grid)
    # dist[x][y] will store the minimum number of moves to reach (x, y)
    dist = [[-1] * n for _ in range(n)]
    
    queue = deque()
    queue.append((startX, startY))
    dist[startX][startY] = 0
    
    while queue:
        x, y = queue.popleft()
        
        if x == goalX and y == goalY:
            return dist[x][y]
            
        current_dist = dist[x][y]
        
        # Move in 4 directions
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            while 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == '.':
                if dist[nx][ny] == -1:
                    dist[nx][ny] = current_dist + 1
                    queue.append((nx, ny))
                elif dist[nx][ny] < current_dist + 1:
                    # If this cell was reached in fewer or equal moves, 
                    # further cells in this direction are already covered optimally.
                    break
                nx += dx
                ny += dy

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    grid = input_data[1:n+1]
    
    startX = int(input_data[n+1])
    startY = int(input_data[n+2])
    goalX = int(input_data[n+3])
    goalY = int(input_data[n+4])
    
    result = minimumMoves(grid, startX, startY, goalX, goalY)
    print(result)

if __name__ == '__main__':
    main()