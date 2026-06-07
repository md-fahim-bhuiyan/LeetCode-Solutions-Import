class Solution:
    def kthRemainingInteger(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        pre = [0]*(n+1)
        for i,x in enumerate(nums):
            pre[i+1] = pre[i] + (x % 2 == 0)
        ans = []
        for l,r,k in queries:
            lo,hi = 1 , k + (r-l+1) + 5
            while lo < hi:
                mid = (lo + hi)//2
                val = 2*mid
                idx = bisect_right(nums , val , l , r+1)
                rem = pre[idx] - pre[l]
                miss = mid - rem
                if miss >= k:
                    hi = mid
                else:
                    lo = mid + 1
            ans.append(2*lo)
        return ans
        