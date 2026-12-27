# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:

        if not head or left == right:
            return head

        dummy = ListNode(0)
        dummy.next = head

        l = dummy

        for i in range(left - 1):
            l = l.next

        h = l.next
        cur = h
        prev = None

        for i in range(right - left + 1):
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp

        l.next = prev
        h.next = cur

        return dummy.next