class Solution:
    def minDays(self, bloomDay, m, k):
        n = len(bloomDay)
        if m * k > n:
            return -1

        def can_make(day):
            bouquets = 0
            consecutive = 0
            for bloom in bloomDay:
                if bloom <= day:
                    consecutive += 1
                    if consecutive == k:
                        bouquets += 1
                        consecutive = 0
                else:
                    consecutive = 0
                if bouquets >= m:
                    return True
            return False

        left, right = 1, max(bloomDay)
        ans = -1

        while left <= right:
            mid = (left + right) // 2
            if can_make(mid):
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        return ans
