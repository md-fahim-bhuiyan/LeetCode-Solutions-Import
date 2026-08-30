class Solution:
    def sumDecoded(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        total_sum = 0

        for val in nums:
            width = val % 10
            d = val // 10
            s = str(d)
            
            x = int(s[:width])
            y = int(s[width:])
            
            decoded_val = pow(x, y, MOD)
            total_sum = (total_sum + decoded_val) % MOD

        return total_sum