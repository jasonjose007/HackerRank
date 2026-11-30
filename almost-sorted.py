# Almost Sorted
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    sorted_arr = sorted(arr)
    diff = [i for i in range(n) if arr[i] != sorted_arr[i]]
    if not diff:
        print("yes")
    elif len(diff) == 2:
        print("yes")
        print(f"swap {diff[0] + 1} {diff[1] + 1}")
    else:
        l, r = diff[0], diff[-1]
        if arr[l:r+1][::-1] == sorted_arr[l:r+1]:
            print("yes")
            print(f"reverse {l + 1} {r + 1}")
        else:
            print("no")

if __name__ == "__main__":
    solve()