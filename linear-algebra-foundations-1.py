# Linear Algebra Foundations #1 - Matrix Addition
# Platform: HackerRank
# Difficulty: Easy
# Topics: Mathematics

matrix_a = [
    [1, 2, 3],
    [2, 3, 4],
    [1, 1, 1]
]

matrix_b = [
    [4, 5, 6],
    [7, 8, 9],
    [4, 5, 7]
]

for i in range(3):
    for j in range(3):
        print(matrix_a[i][j] + matrix_b[i][j])
