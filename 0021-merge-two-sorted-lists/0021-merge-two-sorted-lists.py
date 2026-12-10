# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        m=[]
        n=[]
        while(list1!=None):
            a=list1.val
            m.append(a)
            list1=list1.next
        while(list2!=None):
            b=list2.val
            n.append(b)
            list2=list2.next
        a=m+n
        b=sorted(a)
        res=ListNode(10)
        a=res
        for i in range(len(b)):
            a.next=ListNode(b[i])
            a=a.next
        return res.next
            