from math import gcd

class Solution:
    def maxValidSplits(self, varNum: list[int]) -> int:
        varNnn = len(varNum)
        varPre = [0] * varNnn
        varSuf = [0] * varNnn

        varGcd = 0
        for varIdx, varVal in enumerate(varNum):
            varGcd = gcd(varGcd, varVal)
            varPre[varIdx] = varGcd

        varGcd = 0
        for varIdx in range(varNnn - 1, -1, -1):
            varGcd = gcd(varGcd, varNum[varIdx])
            varSuf[varIdx] = varGcd

        varDif = [0] * (varNnn + 1)
        varFix = [0] * varNnn
        varCri = []
        varGcd = 0

        for varIdx, varVal in enumerate(varNum):
            varOld = varGcd

            for varEnt in varCri:
                varEnt[1] = gcd(varEnt[1], varVal)

            varGcd = gcd(varGcd, varVal)
            varCri = [varEnt for varEnt in varCri if varEnt[1] != varGcd]

            if varOld != varGcd:
                varCri.append([varIdx, varOld])

            varBnd = varIdx + 1
            if varBnd >= varNnn:
                continue

            varLft = varPre[varIdx]
            varRgt = varSuf[varBnd]

            if varBnd >= 2:
                if varLft == varRgt:
                    varDif[0] += 1
                    varDif[varBnd] -= 1
                    for varIdx2, varVal2 in varCri:
                        varFix[varIdx2] -= 1
                else:
                    for varIdx2, varVal2 in varCri:
                        if varVal2 == varRgt:
                            varFix[varIdx2] += 1
                            break

        varCri = []
        varGcd = 0

        for varIdx in range(varNnn - 1, -1, -1):
            varVal = varNum[varIdx]
            varOld = varGcd

            for varEnt in varCri:
                varEnt[1] = gcd(varEnt[1], varVal)

            varGcd = gcd(varGcd, varVal)
            varCri = [varEnt for varEnt in varCri if varEnt[1] != varGcd]

            if varOld != varGcd:
                varCri.append([varIdx, varOld])

            varBnd = varIdx
            if varBnd <= 0:
                continue

            varLft = varPre[varBnd - 1]
            varRgt = varSuf[varBnd]

            if varBnd <= varNnn - 2:
                if varLft == varRgt:
                    varDif[varBnd + 1] += 1
                    varDif[varNnn] -= 1
                    for varIdx2, varVal2 in varCri:
                        if varIdx2 > varBnd:
                            varFix[varIdx2] -= 1
                else:
                    for varIdx2, varVal2 in varCri:
                        if varIdx2 > varBnd and varVal2 == varLft:
                            varFix[varIdx2] += 1
                            break

        varAns = 0
        varCur = 0
        for varIdx in range(varNnn - 1):
            if varPre[varIdx] == varSuf[varIdx + 1]:
                varAns += 1

        varBest = varAns
        for varIdx in range(varNnn):
            varCur += varDif[varIdx]
            varBest = max(varBest, varCur + varFix[varIdx])

        return varBest