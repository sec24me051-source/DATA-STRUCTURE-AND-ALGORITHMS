# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        m=[]
        while(head):
            a=head.val
            m.append(a)
            head=head.next
        s=m[::-1]
        if(m==s):
            return True
        else:
            return False

        