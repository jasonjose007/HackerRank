# Find Merge Point of Two Lists
# Platform: HackerRank
# Difficulty: Easy
# Topics: Data Structures

import sys

def findMergeNode(head1, head2):
    curr1 = head1
    curr2 = head2
    while curr1 != curr2:
        curr1 = curr1.next if curr1 else head2
        curr2 = curr2.next if curr2 else head1
    return curr1.data
