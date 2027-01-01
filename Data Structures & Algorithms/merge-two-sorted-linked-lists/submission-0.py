# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode(0)
        tail = dummy

        l1 = list1
        l2 = list2

        while l1 and l2:

            # we gotta compare and add into tail 
            if l1.val < l2.val:
                tail.next =  l1
                tail = tail.next
                # move the l1 pointer 
                l1 = l1.next
            else:
                # merge l2
                tail.next = l2
                tail= tail.next
                # move l2 pointer
                l2 = l2.next

        tail.next = l1 if l1 else l2
        tail=tail.next
        
        return dummy.next