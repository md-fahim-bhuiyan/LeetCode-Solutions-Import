class Solution:
    def countValidSequences(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        
        def comb(n_val, r_val):
            if r_val < 0 or r_val > n_val:
                return 0
            return math.comb(n_val, r_val) % MOD

        total_sequences = comb(n - 1, k - 1)
        
        if (n - k) % 2 != 0:
            return total_sequences
            
        m = (n - k) // 2
        odd_sequences = comb(m + k - 1, k - 1)
        
        return (total_sequences - odd_sequences) % MOD