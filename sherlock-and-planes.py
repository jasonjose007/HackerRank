# Sherlock and Planes
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        p = []
        for _ in range(4):
            p.append((int(data[idx]), int(data[idx+1]), int(data[idx+2])))
            idx += 3
        
        # Vectors from p[0] to p[1], p[2], p[3]
        v1 = (p[1][0] - p[0][0], p[1][1] - p[0][1], p[1][2] - p[0][2])
        v2 = (p[2][0] - p[0][0], p[2][1] - p[0][1], p[2][2] - p[0][2])
        v3 = (p[3][0] - p[0][0], p[3][1] - p[0][1], p[3][2] - p[0][2])
        
        # Scalar triple product: v1 . (v2 x v3)
        # Determinant of the matrix formed by v1, v2, v3
        cross_x = v2[1] * v3[2] - v2[2] * v3[1]
        cross_y = v2[2] * v3[0] - v2[0] * v3[2]
        cross_z = v2[0] * v3[1] - v2[1] * v3[0]
        
        det = v1[0] * cross_x + v1[1] * cross_y + v1[2] * cross_z
        
        if det == 0:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()