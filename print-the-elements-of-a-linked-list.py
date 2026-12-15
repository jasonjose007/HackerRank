# Print the Elements of a Linked List
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

import sys

def printLinkedList(head):
    current = head
    while current is not None:
        print(current.data)
        current = current.next
