class Solution:
    def nextLargerNodes(self, head):
        vals = []
        while head:
            vals.append(head.val)
            head = head.next

        n = len(vals)
        ans = [0] * n
        stack = []  # store indices whose next greater element is not found yet

        for i in range(n):
            while stack and vals[i] > vals[stack[-1]]:
                idx = stack.pop()
                ans[idx] = vals[i]
            stack.append(i)

        return ans
