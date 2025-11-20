class Solution:
    def splitArray(self, nums: List[int]) -> int:
        n = len(nums)
        isp = [True]*n
        if n > 0: isp[0] = False
        if n > 1: isp[1] = False
        m = int((n-1) ** 0.5)
        for p in range(2, m+1):
            if isp[p]:
                for j in range(p*p,n,p):
                    isp[j] = False
        sa=sb=0
        for i, v in enumerate(nums):
            if isp[i]:
                sa += v
            else:
                sb += v
        return abs(sa-sb)