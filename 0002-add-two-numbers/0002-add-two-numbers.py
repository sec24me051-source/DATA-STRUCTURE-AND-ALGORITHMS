# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:


        
        prev = None
        cur = l1

        while cur:
            nextnode = cur.next
            cur.next = prev
            prev = cur
            cur = nextnode
        while prev:
            m.append(prev.val)
            prev=prev.next

        govind=None
        rent=l2
        while(l2):
            n=l2.next
            l2.next=govind
            govind=l2
            l2=n
        while(rent):
            n.append(rent.val)
            rent=rent.next




        