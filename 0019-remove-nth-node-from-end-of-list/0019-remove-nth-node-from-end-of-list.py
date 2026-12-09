# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        d=ListNode(0)
        d.next=head
        f=d
        b=d
        for i in range(n+1):
            f=f.next
        while(f):
            f=f.next
            b=b.next
        b.next=b.next.next
        return d.next

        