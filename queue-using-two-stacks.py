# Queue using Two Stacks
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def solve():
    input = sys.stdin.read
    data = input().splitlines()
    if not data:
        return

    q = int(data[0])
    stack_enqueue = []
    stack_dequeue = []

    def shift_stacks():
        if not stack_dequeue:
            while stack_enqueue:
                stack_dequeue.append(stack_enqueue.pop())

    output = []
    for i in range(1, q + 1):
        query = data[i].split()
        q_type = query[0]

        if q_type == '1':
            stack_enqueue.append(query[1])
        elif q_type == '2':
            shift_stacks()
            if stack_dequeue:
                stack_dequeue.pop()
        elif q_type == '3':
            shift_stacks()
            if stack_dequeue:
                output.append(stack_dequeue[-1])

    print('\n'.join(output))

if __name__ == '__main__':
    solve()