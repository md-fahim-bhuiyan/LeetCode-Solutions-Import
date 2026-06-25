class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        res = 0
        for i in range(n):
            cnt = 0
            freq = 0
            for j in range(i, n):
                if nums[j] == target:
                    freq += 1
                length = j - i + 1
                if freq * 2 > length:
                    res += 1
        return res