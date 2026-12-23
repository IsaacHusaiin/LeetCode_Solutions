# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        cur_node= head

        while cur_node is not None :
            if cur_node in seen:
                return True
            else: 
                seen.add(cur_node)
                cur_node = cur_node.next
        return False
