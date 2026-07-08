from typing import List
from bisect import bisect_left, bisect_right
class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        pos = []
        digits = []
        for i, ch in enumerate(s):
            if ch != '0':
                pos.append(i)
                digits.append(int(ch))
        k = len(digits)
        pow10 = [1] * (k + 1)
        for i in range(1, k + 1):
            pow10[i] = (pow10[i - 1] * 10) % MOD
        pref_sum = [0] * (k + 1)
        pref_num = [0] * (k + 1)
        for i in range(k):
            pref_sum[i + 1] = pref_sum[i] + digits[i]
            pref_num[i + 1] = (pref_num[i] * 10 + digits[i]) % MOD
        ans = []
        for l, r in queries:
            left_idx = bisect_left(pos, l)
            right_idx = bisect_right(pos, r) - 1
            if left_idx > right_idx:
                ans.append(0)
                continue
            length = right_idx - left_idx + 1
            digit_sum = pref_sum[right_idx + 1] - pref_sum[left_idx]
            x = (pref_num[right_idx + 1] - pref_num[left_idx] * pow10[length]) % MOD
            ans.append((x * digit_sum) % MOD)
        return ans