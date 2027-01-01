# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        #first make prev as None
        prev = None
        #start the loop 
        while current is not None:
            #before assigng current we gotta store next somewhere otherwise we will losse the link and connection
            next_node= current.next
            current.next = prev

            #update prev
            prev = current
            #what happens to current
            current = next_node
        return prev
        