class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        s1 = ""
        s2 = ""
        while l1:
            s1 += str(l1.val)
            l1 = l1.next
        num1 = int(s1[::-1])

        while l2:
            s2 += str(l2.val)
            l2 = l2.next
        num2 = int(s2[::-1])
        total = num1 + num2
        result = None
        for dig in str(total):
            result = ListNode(int(dig), result)
        return result
