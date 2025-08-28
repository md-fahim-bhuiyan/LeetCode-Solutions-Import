class Solution:
    MOD = 10**9 + 7

    def maxNiceDivisors(self, primeFactors: int) -> int:
        if primeFactors <= 3:
            return primeFactors
        if primeFactors % 3 == 0:
            return self.modPow(3, primeFactors // 3) % self.MOD
        if primeFactors % 3 == 1:
            return (4 * self.modPow(3, (primeFactors - 4) // 3)) % self.MOD
        return (2 * self.modPow(3, (primeFactors - 2) // 3)) % self.MOD

    def modPow(self, x: int, n: int) -> int:
        if n == 0:
            return 1
        if n % 2 == 1:
            return (x * self.modPow(x % self.MOD, n - 1)) % self.MOD
        return self.modPow((x * x) % self.MOD, n // 2) % self.MOD
