# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        m=''
        n=''
        while(l1):
            c=str(l1.val)
            m+=c
            l1=l1.next
        while(l2):
            d=str(l2.val)
            n+=d
            l2=l2.next
        a=m[::-1]
        b=n[::-1]
        c=int(a)+int(b)
        
        d=str(c)[::-1]
        res=ListNode(10)
        t=res
        
        for i in range(len(d)):
            g=int(d[i])
            t.next=ListNode(g)
            t=t.next
        return res.next
