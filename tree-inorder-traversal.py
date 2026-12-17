# Tree: Inorder Traversal
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None
        

def inOrder(root):
    result = []
    
    def traverse(node):
        if node is not None:
            traverse(node.left)
            result.append(str(node.info))
            traverse(node.right)
            
    traverse(root)
    print(" ".join(result))