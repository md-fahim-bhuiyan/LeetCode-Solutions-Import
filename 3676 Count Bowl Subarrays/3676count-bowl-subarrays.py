class Solution:
    def bowlSubarrays(self, nums: List[int]) -> int:
        n,s=len(nums),[]
        c=0
        for x in nums:
            while s and s[-1] < x:
                s.pop()
                c+=1
            if s:  c+=1
            s.append(x)
        return c-(n-1)