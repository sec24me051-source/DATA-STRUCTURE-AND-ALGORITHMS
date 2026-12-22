# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        a=ListNode(0)
        b=ListNode(0)
        c=a
        d=b
        p=1
        while(head):
            nextnode=head.next
            if(p%2==1):
                c.next=head
                c=c.next
            else:
                d.next=head
                d=d.next
            head=nextnode
            p+=1
        c.next=b.next
        d.next=None
        return a.next