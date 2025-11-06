class Solution:
    def constructArray(self, n: int, k: int) -> list[int]:
        res = []
        left, right = 1, k + 1
        
        # First k+1 numbers to generate exactly k distinct differences
        for i in range(k + 1):
            if i % 2 == 0:
                res.append(left)
                left += 1
            else:
                res.append(right)
                right -= 1
        
        # Append remaining numbers in increasing order
        for i in range(k + 2, n + 1):
            res.append(i)
        
        return res
