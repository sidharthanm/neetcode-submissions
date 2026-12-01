# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        forward= head
        backward = head
        for _ in range(n):
            forward = forward.next

        if not forward:
            return head.next

        while forward.next:
            backward= backward.next
            forward = forward.next

        backward.next = backward.next.next

        return head    

        
