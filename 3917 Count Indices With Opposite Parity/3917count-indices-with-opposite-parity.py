class Solution:
    def countOppositeParity(self, nums: list[int]) -> list[int]:
        n=len(nums)
        res=[0]*n
        e=0
        o=0
        for i in range(n-1,-1,-1):
            if nums[i]%2==0:
                res[i]=o
                e+=1
            else:
                res[i]=e
                o+=1
        return res