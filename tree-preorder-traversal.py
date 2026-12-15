# Tree: Preorder Traversal
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None

def preOrder(root):
    if root is None:
        return
    
    result = []
    
    def traverse(node):
        if node is not None:
            result.append(str(node.info))
            traverse(node.left)
            traverse(node.right)
            
    traverse(root)
    print(" ".join(result))