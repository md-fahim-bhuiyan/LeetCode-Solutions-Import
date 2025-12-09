class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0
        for i in range(32):
            bit_count = sum((num >> i) & 1 for num in nums)
            if bit_count % 3:
                # Handle negative numbers
                if i == 31:
                    res -= (1 << i)
                else:
                    res |= (1 << i)
        return res
