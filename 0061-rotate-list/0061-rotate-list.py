# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, l: int) -> ListNode | None:
        if not head or not head.next:
            return head
        govind=head
        n=1
        while(govind.next):
            govind=govind.next
            n+=1
        l=l%n
        if l==0:
            return  head
        govind=head
        for i in range(n-l-1):
            govind=govind.next
        raj=govind.next
        govind.next=None
        f=raj
        while(f.next):
            f=f.next
        f.next=head
        govind.next=None
        return raj
        