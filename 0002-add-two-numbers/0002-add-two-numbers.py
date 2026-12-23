# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)  
        tail = dummy 
        carry = 0

        while l1 or l2 or carry:
            total = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
            tail.next = ListNode(total % 10)
            tail = tail.next
            carry = total //10

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next

