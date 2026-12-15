
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:

        dumy = ListNode(0)
        dumy.next = head
        gp = dumy

        while True:
            kth = gp

            for i in range(k):
                kth = kth.next

                if kth is None:
                    return dumy.next

            gn = kth.next

            p = gn
            c = gp.next

            while c != gn:
                n = c.next
                c.next = p
                p = c
                c = n

            temp = gp.next
            gp.next = kth
            gp = temp 