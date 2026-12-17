# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        dumy=ListNode(10)
        dumy.next = head
        c=dumy
        while(c.next):
            if(c.next.val==val):
                c.next=c.next.next
            else:
                c=c.next
        return dumy.next