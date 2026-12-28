# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        pugal=ListNode(0)
        pugal.next=head
        govind=pugal
        for i in range(left-1):
            govind=govind.next
        gobi=govind.next
        mani=gobi
        prev=None
        for i in range(right-left+1):
            temp=gobi.next
            gobi.next=prev
            prev=gobi
            gobi=temp
        govind.next=prev
        mani.next=gobi
    
        return pugal.next
            