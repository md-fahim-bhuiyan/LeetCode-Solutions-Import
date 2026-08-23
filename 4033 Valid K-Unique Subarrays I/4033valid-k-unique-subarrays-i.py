class Solution:
    def validSubarrays(self, nums: List[int], k: int, queries: List[List[int]]) -> List[bool]:
        n = len(nums)
        q = len(queries)
        block = int(n ** 0.5) + 1

        queries_with_id = [(l, r, i) for i, (l, r) in enumerate(queries)]
        queries_with_id.sort(
            key=lambda x: (
                x[0] // block,
                x[1] if (x[0] // block) % 2 == 0 else -x[1]
            )
        )

        freq = [0] * (max(nums) + 1)
        distinct = 0
        odd = 0
        left = 0
        right = -1

        ans = [False] * q

        def add(x):
            nonlocal distinct, odd

            if freq[x] == 0:
                distinct += 1

            if freq[x] & 1:
                odd -= 1

            freq[x] += 1

            if freq[x] & 1:
                odd += 1

        def remove(x):
            nonlocal distinct, odd

            if freq[x] & 1:
                odd -= 1

            freq[x] -= 1

            if freq[x] == 0:
                distinct -= 1

            if freq[x] & 1:
                odd += 1

        for l, r, idx in queries_with_id:
            while left > l:
                left -= 1
                add(nums[left])

            while right < r:
                right += 1
                add(nums[right])

            while left < l:
                remove(nums[left])
                left += 1

            while right > r:
                remove(nums[right])
                right -= 1

            ans[idx] = distinct == k and odd == 0

        return ans