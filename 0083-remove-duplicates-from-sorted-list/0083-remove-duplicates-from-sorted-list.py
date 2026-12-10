# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        m=[]
        while(head!=None):
            a=head.val
            m.append(a)
            head=head.next
        res=sorted(set(m))
        c=ListNode(-1)
        g=c
        for i in res:
            g.next=ListNode(i)
            g=g.next
        return c.next        