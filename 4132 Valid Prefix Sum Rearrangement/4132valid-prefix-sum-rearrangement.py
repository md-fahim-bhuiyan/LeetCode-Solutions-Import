class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        tot = sum(nums)

        if tot == k:
            return []
        if tot < k:
            return nums

        idx = -1
        for i in range(n - 1):
            if nums[i] != nums[-1]:
                idx = i
                break

        if idx == -1:
            return [] if k % nums[0] == 0 else nums

        nums[idx], nums[n - 2] = nums[n - 2], nums[idx]

        s = 0
        for i in range(n - 1):
            if s + nums[i] == k:
                j = n - 1 if nums[n - 1] != nums[i] else n - 2
                nums[i], nums[j] = nums[j], nums[i]
                nums[i + 1], nums[j] = nums[j], nums[i + 1]
                break
            s += nums[i]

        return nums