class Solution:
    def maxValidSplits(self, nums: list[int]) -> int:
        varN = len(nums)
        varAns = 0

        for varDel in range(-1, varN):
            varArr = [nums[varI] for varI in range(varN) if varI != varDel]
            varM = len(varArr)

            if varM < 2:
                continue

            varSuf = [0] * (varM + 1)
            for varI in range(varM - 1, -1, -1):
                varSuf[varI] = gcd(varSuf[varI + 1], varArr[varI])

            varGcd = 0
            varCnt = 0

            for varI in range(varM - 1):
                varGcd = gcd(varGcd, varArr[varI])
                if varGcd == varSuf[varI + 1]:
                    varCnt += 1

            varAns = max(varAns, varCnt)

        return varAns