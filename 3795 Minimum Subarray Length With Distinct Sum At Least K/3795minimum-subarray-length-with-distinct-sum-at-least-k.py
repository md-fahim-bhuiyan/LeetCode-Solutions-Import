class Solution:
    def minLength(self, nums: List[int], k: int) -> int:
        freq = defaultdict(int)
        distinct_sum = 0
        left = 0
        ans = float('inf')

        for right in range(len(nums)):
            if freq[nums[right]] == 0:
                distinct_sum += nums[right]
            freq[nums[right]] += 1

            while distinct_sum >= k:
                ans = min(ans, right - left + 1)
                freq[nums[left]] -= 1
                if freq[nums[left]] == 0:
                    distinct_sum -= nums[left]
                left += 1

        return ans if ans != float('inf') else -1