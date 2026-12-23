# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        prev=None
        while(head):
            nextnode=head.next
            head.next=prev
            prev=head
            head=nextnode
        g=1
        d=ListNode(0)
        d.next=prev
        c=d

        while(g<n):
            c=c.next
            g+=1
        c.next=c.next.next
        prev=d.next
        govind=None
        while(prev):
            raj=prev.next
            prev.next=govind
            govind=prev
            prev=raj
        return govind