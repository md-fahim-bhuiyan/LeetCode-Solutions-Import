class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        def count_le(x):
            cnt = 0
            for i in range(1, m + 1):
                cnt += min(x // i, n)
            return cnt

        left, right = 1, m * n
        while left < right:
            mid = (left + right) // 2
            if count_le(mid) < k:
                left = mid + 1
            else:
                right = mid
        return left
