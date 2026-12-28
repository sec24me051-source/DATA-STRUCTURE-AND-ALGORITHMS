# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        prev=None
        while(head):
            temp=head.next
            head.next=prev
            prev=head
            head=temp
        govind=1
        c=ListNode()
        c.next=prev
        j=c
        while(govind<n):
            j=j.next
            govind+=1
        j.next=j.next.next
        c=c.next
        prev=None
        while(c):
            temp=c.next
            c.next=prev
            prev=c
            c=temp
        return prev






















