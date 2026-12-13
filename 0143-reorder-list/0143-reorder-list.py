# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        s=head
        f=head
        while f.next and f.next.next:
            s=s.next
            f=f.next.next
        d=s.next
        s.next=None

        p=None
        c=d
        while(c):
            t=c.next
            c.next=p
            p=c
            c=t

        first=head
        second=p
        while(second):
            t1=first.next
            t2=second.next
            first.next=second
            second.next=t1
            first = t1
            second = t2