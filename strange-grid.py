# Strange Grid Again
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    r = int(input_data[0])
    c = int(input_data[1])
    
    # Rows are 1-indexed from bottom to top.
    # Let's convert to 0-indexed: row_0 = r - 1, col_0 = c - 1.
    row_0 = r - 1
    col_0 = c - 1
    
    # Observe the grid:
    # Row 0: 0, 2, 4, 6, 8 (Even columns: 0, 2, 4, 6, 8)
    # Row 1: 1, 3, 5, 7, 9 (Odd columns: 1, 3, 5, 7, 9)
    # Row 2: 10, 12, 14, 16, 18
    # Row 3: 11, 13, 15, 17, 19
    #
    # Notice pairs of rows (0 & 1), (2 & 3), (4 & 5), ...
    # For every pair of rows, 10 numbers are used.
    # Specifically, pair group `g = row_0 // 2`:
    # The starting number for pair group `g` is `g * 10`.
    # Within a pair group:
    # If row_0 is even (e.g., row 0, 2, 4... relative to pair), values are even: base + 2 * col_0
    # If row_0 is odd, values are odd: base + 1 + 2 * col_0
    
    g = row_0 // 2
    base = g * 10
    
    if row_0 % 2 == 0:
        ans = base + 2 * col_0
    else:
        ans = base + 1 + 2 * col_0
        
    print(ans)

if __name__ == '__main__':
    solve()