class Solution:
    def sumOfNumbers(self, l: int, r: int, k: int) -> int:
        MOD = 10**9 + 7
        
        m = r - l + 1
        sum_digits = (l + r) * m // 2
        
        term1 = sum_digits % MOD
        term2 = pow(m, k - 1, MOD)
        
        num = (pow(10, k, MOD) - 1 + MOD) % MOD
        inv9 = pow(9, MOD - 2, MOD)
        term3 = (num * inv9) % MOD
        
        ans = (term1 * term2) % MOD
        ans = (ans * term3) % MOD
        
        return ans
        