class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        cnt = 0
        while True:
            flg = True
            mi = 100000
            idx = -1
            for i in range(1, len(nums)):
                if nums[i - 1] > nums[i]:
                    flg = False
                if nums[i - 1] + nums[i] < mi:
                    mi = nums[i - 1] + nums[i]
                    idx = i - 1
            if flg: break
            cnt += 1
            nums[idx:idx + 2] = [mi]
        return cnt