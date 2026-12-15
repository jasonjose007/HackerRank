# Binary Search Tree : Insertion
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None
        self.level = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, val):
        if self.root is None:
            self.root = Node(val)
        else:
            current = self.root
            while True:
                if val < current.info:
                    if current.left is None:
                        current.left = Node(val)
                        break
                    current = current.left
                elif val > current.info:
                    if current.right is None:
                        current.right = Node(val)
                        break
                    current = current.right
                else:
                    break
        return self.root

def insert(root, val):
    if root is None:
        return Node(val)
    
    current = root
    while True:
        if val < current.info:
            if current.left is None:
                current.left = Node(val)
                break
            current = current.left
        elif val > current.info:
            if current.right is None:
                current.right = Node(val)
                break
            current = current.right
        else:
            break
            
    return root