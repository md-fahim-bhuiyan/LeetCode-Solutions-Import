class Solution:
    def isPalindrome(self, h: Optional[ListNode]) -> bool:
        slow = fast = h
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        prev = None
        while slow:
            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt
        while prev:
            if h.val != prev.val:
                return False
            h, prev = h.next, prev.next
        return True
