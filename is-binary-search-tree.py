# Is This a Binary Search Tree?
# Platform: HackerRank
# Difficulty: Medium
# Topics: Data Structures

import sys

# The Node class is usually defined as follows:
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None

def check_binary_search_tree_(root):
    def validate(node, min_val, max_val):
        if not node:
            return True
        if not (min_val < node.data < max_val):
            return False
        return (validate(node.left, min_val, node.data) and 
                validate(node.right, node.data, max_val))

    return validate(root, float('-inf'), float('inf'))