class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        present = set(nums)
        res = []
        curr = lower
        
        while curr <= upper:
            if curr not in present:
                start = curr
                while curr <= upper and curr not in present:
                    curr += 1
                res.append([start, curr - 1])
            else:
                curr += 1
                
        return res