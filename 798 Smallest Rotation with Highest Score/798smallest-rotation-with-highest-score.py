class Solution:
    def bestRotation(self, nums: list[int]) -> int:
        n = len(nums)
        change = [0] * n
        
        for i, num in enumerate(nums):
            # The rotation interval where nums[i] contributes 0 points:
            # nums[i] > index after rotation -> bad interval
            start = (i - num + 1 + n) % n
            end = (i + 1) % n
            change[start] -= 1
            change[end] += 1
            if start > end:
                change[0] -= 1

        max_score = -n
        score = 0
        best_k = 0
        for k in range(n):
            score += change[k]
            if score > max_score:
                max_score = score
                best_k = k
        return best_k
