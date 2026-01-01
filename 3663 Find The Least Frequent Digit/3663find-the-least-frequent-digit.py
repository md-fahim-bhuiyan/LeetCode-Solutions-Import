class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        freq = [0] * 10
        
        for ch in str(n):
            freq[int(ch)] += 1
        
        min_freq = float('inf')
        ans = 0
        
        for digit in range(10):
            if freq[digit] > 0 and freq[digit] < min_freq:
                min_freq = freq[digit]
                ans = digit
        
        return ans
