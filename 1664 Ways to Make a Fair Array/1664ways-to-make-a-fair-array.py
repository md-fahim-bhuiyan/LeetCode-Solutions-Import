class Solution:
    def waysToMakeFair(self, nums):
        n = len(nums)

        preEven = [0]*n
        preOdd = [0]*n

        # build prefix sums
        for i, val in enumerate(nums):
            if i == 0:
                if i % 2 == 0:
                    preEven[i] = val
                else:
                    preOdd[i] = val
            else:
                preEven[i] = preEven[i-1]
                preOdd[i] = preOdd[i-1]
                if i % 2 == 0:
                    preEven[i] += val
                else:
                    preOdd[i] += val

        totalEven = preEven[-1]
        totalOdd = preOdd[-1]

        ans = 0

        for i in range(n):
            leftEven = preEven[i-1] if i > 0 else 0
            leftOdd  = preOdd[i-1] if i > 0 else 0

            rightEven = totalEven - preEven[i]
            rightOdd  = totalOdd - preOdd[i]

            # after removal: right side flips parity
            newEven = leftEven + rightOdd
            newOdd  = leftOdd + rightEven

            if newEven == newOdd:
                ans += 1

        return ans
