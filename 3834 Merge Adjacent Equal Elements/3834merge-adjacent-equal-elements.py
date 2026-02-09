class Solution:
    def mergeAdjacent(self, nums: list[int]) -> list[int]:
        stack = []
        
        for num in nums:
            while stack and stack[-1] == num:
                num += stack.pop()
            stack.append(num)
            
        return stack