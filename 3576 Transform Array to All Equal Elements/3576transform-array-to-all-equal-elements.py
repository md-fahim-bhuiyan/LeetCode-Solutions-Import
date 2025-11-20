class Solution:
    def canMakeEqual(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        for t in (1, -1):
            b = [1 if nums[i] != t else 0 for i in range(n)]
            cnt = 0
            for i in range(n - 1):
                if b[i]:
                    cnt += 1
                    b[i] = 0
                    b[i + 1] ^= 1
            if b[-1] == 0 and cnt <= k:
                return True
        return False