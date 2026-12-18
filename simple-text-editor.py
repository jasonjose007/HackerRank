# Simple Text Editor
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
    
    num_ops = int(input_data[0].strip())
    
    current_string = []
    history = []
    output = []
    
    for i in range(1, num_ops + 1):
        if i >= len(input_data):
            break
        parts = input_data[i].split()
        op_type = parts[0]
        
        if op_type == '1':
            s_to_append = parts[1]
            history.append((1, s_to_append))
            current_string.extend(s_to_append)
        elif op_type == '2':
            k = int(parts[1])
            deleted_chars = current_string[-k:]
            history.append((2, "".join(deleted_chars)))
            del current_string[-k:]
        elif op_type == '3':
            k = int(parts[1])
            output.append(current_string[k - 1])
        elif op_type == '4':
            if history:
                last_op = history.pop()
                if last_op[0] == 1:
                    length = len(last_op[1])
                    del current_string[-length:]
                elif last_op[0] == 2:
                    current_string.extend(last_op[1])
                    
    sys.stdout.write("\n".join(output) + "\n")

if __name__ == '__main__':
    solve()