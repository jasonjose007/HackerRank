# Quicksort 1 - Partition
# Platform: HackerRank
# Difficulty: Easy
# Topics: Algorithms

def quickSort(arr):
    p = arr[0]
    left = []
    equal = []
    right = []
    for x in arr:
        if x < p:
            left.append(x)
        elif x == p:
            equal.append(x)
        else:
            right.append(x)
    return left + equal + right

if __name__ == '__main__':
    n = int(input().strip())
    arr = list(map(int, input().strip().split()))
    result = quickSort(arr)
    print(*result)