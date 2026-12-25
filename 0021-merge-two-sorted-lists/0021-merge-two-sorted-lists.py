# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        tail = dummy
        f_head = list1
        s_head = list2

        while f_head and s_head:
            if f_head.val <= s_head.val:
                tail.next = f_head
                f_head = f_head.next
            else:
                tail.next =s_head
                s_head=s_head.next
            tail = tail.next
            
        tail.next = f_head if f_head else s_head
        return dummy.next



