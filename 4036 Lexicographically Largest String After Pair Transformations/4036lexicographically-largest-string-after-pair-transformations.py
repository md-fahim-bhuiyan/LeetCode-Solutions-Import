class Solution:
    def largestString(self, nums: list[int]) -> list[str]:
        varAns = []

        for varNum in nums:
            varRes = []
            varPos = 25

            while varNum:
                varPow = 1 << varPos
                if varNum >= varPow:
                    varCnt = varNum // varPow
                    varRes.append(chr(97 + varPos) * varCnt)
                    varNum %= varPow
                varPos -= 1

            varAns.append("".join(varRes))

        return varAns