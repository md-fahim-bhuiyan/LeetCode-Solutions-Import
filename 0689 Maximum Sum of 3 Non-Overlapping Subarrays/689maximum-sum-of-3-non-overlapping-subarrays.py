class Solution:
    def maxSumOfThreeSubarrays(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        window_sum = [0] * (n - k + 1)
        curr_sum = sum(nums[:k])
        window_sum[0] = curr_sum

        # Precompute sum of every subarray of length k
        for i in range(1, n - k + 1):
            curr_sum += nums[i + k - 1] - nums[i - 1]
            window_sum[i] = curr_sum

        # best_left[i] = index of max sum subarray in window_sum[0..i]
        best_left = [0] * len(window_sum)
        best = 0
        for i in range(len(window_sum)):
            if window_sum[i] > window_sum[best]:
                best = i
            best_left[i] = best

        # best_right[i] = index of max sum subarray in window_sum[i..end]
        best_right = [0] * len(window_sum)
        best = len(window_sum) - 1
        for i in range(len(window_sum) - 1, -1, -1):
            if window_sum[i] >= window_sum[best]:
                best = i
            best_right[i] = best

        # find max total for middle interval
        ans = [-1, -1, -1]
        max_total = 0
        for mid in range(k, len(window_sum) - k):
            left = best_left[mid - k]
            right = best_right[mid + k]
            total = window_sum[left] + window_sum[mid] + window_sum[right]
            if total > max_total:
                max_total = total
                ans = [left, mid, right]

        return ans
