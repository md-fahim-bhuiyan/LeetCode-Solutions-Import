class Solution:
    def countQuadruplets(self, nums):
        n = len(nums)
        count = 0
        # Brute-force all quadruplets a < b < c < d
        for a in range(n - 3):
            for b in range(a + 1, n - 2):
                for c in range(b + 1, n - 1):
                    for d in range(c + 1, n):
                        if nums[a] + nums[b] + nums[c] == nums[d]:
                            count += 1
        return count
