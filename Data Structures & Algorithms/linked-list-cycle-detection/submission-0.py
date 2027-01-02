# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head):
        visited = set()
        current = head
        # traverse linked list and chcek is node exist in set then return true else append set
        while current is not None: # While current
            if current in visited:
                return True
            else:
                visited.add(current)
            current = current.next
        return False