class Solution:
    def maxFixedPoints(self, nums: list[int]) -> int:
        q=[]
        for i,x in enumerate(nums):
            if x<=i:
                q.append((x,i-x))

        q.sort(key=lambda p:(p[0],-p[1]))

        t=[]
        for _,d in q:
            idx=bisect.bisect_right(t,d)
            if idx ==len(t):
                t.append(d)
            else:
                t[idx]=d
        return len(t)