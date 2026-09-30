class Solution:
    def maxValue(self, nums: List[int]) -> int:
        S = 0
        max_delta = 0
        max_S_even = float('-inf')
        max_S_odd = 0

        for r, num in enumerate(nums):
            if r % 2 == 0:
                S += num
                if max_S_even != float('-inf'):
                    current_delta = 2 * (max_S_even - S)
                    if current_delta > max_delta:
                        max_delta = current_delta
                if S > max_S_even:
                    max_S_even = S
            else:
                S -= num
                current_delta = 2 * (max_S_odd - S)
                if current_delta > max_delta:
                    max_delta = current_delta
                if S > max_S_odd:
                    max_S_odd = S

        return S + max_delta