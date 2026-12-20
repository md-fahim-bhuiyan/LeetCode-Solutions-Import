class Solution:
    def minOperations(self, nums: list[int], locked: list[int], k: int) -> int:
        n = len(nums)
        mx = 0
        cross = [False] * (n-1)
        for i in range(n - 1):
            if nums[i] > mx:
                mx = nums[i]
            if mx > i + 1:
                cross[i] = True
                
        req = [False] * n
        for i in range(n - 1):
            if cross[i]:
                req[i] = True
                req[i + 1] = True
                
        req_unl = 0
        for i in range(n):
            if req[i] and locked[i] == 1:
                req_unl += 1
                
        if req_unl > k:
            return -1
            
        fenwick = [0] * (n + 1)
        inv_cnt = 0
        for i in range(n):
            x = nums[i]
            
            s = 0
            idx = x
            while idx > 0:
                s += fenwick[idx]
                idx -= idx & (-idx)
            inv_cnt += i - s
            
            idx = x
            while idx <= n:
                fenwick[idx] += 1
                idx += idx & (-idx)
                
        return req_unl + inv_cnt