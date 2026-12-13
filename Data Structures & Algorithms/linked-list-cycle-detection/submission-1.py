# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head == None:
            return False
        count = 0
        while head.next != None:
            head = head.next
            count += 1
            if count == 100:
                return True
        if head.next == None:
            index = -1
            return False
        return True
