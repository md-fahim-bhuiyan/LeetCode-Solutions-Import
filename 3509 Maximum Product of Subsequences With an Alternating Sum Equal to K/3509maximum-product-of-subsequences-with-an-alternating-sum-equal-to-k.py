class Solution:
    def maxProduct(self, nums: List[int], target: int, limit: int) -> int:
        # 包含 0 的之后再说
        tmp0 = [[] for _ in range(13)]
        tmp1 = [[] for _ in range(13)]
        
        vis0 = set()
        vis1 = set()
        n = len(nums)
        
        for v in nums:
            if v == 0: continue
            
            v0 = []
            v1 = []

            if v <= limit:
                vis0.add((v, v))
                for j in range(13):
                    v0.append((v, v))
            
            while tmp0[v]:
                x, y = tmp0[v].pop()
                nx = x - v
                ny = y * v
                
                if ny <= limit and (nx, ny) not in vis1:
                    vis1.add((nx, ny))
                    v1.append((nx, ny))
            
            while tmp1[v]:
                x, y = tmp1[v].pop()
                nx = x + v
                ny = y * v
                
                if ny <= limit and (nx, ny) not in vis0:
                    vis0.add((nx, ny))
                    v0.append((nx, ny))
            
            for x, y in v0:
                for i in range(13):
                    tmp0[i].append((x, y))
            
            for x, y in v1:
                for i in range(13):
                    tmp1[i].append((x, y))
        
        res = -1
        for x, y in vis0:
            if x == target and y > res:
                res = y
        for x, y in vis1:
            if x == target and y > res:
                res = y
        if res > 0: return res
        
        @cache
        def f(idx, cur, status, flg):
            if idx == n: return (cur == target) and flg
            if f(idx + 1, cur, status, flg): return True
            
            nflg = flg if nums[idx] else True
            if f(idx + 1, cur + status * nums[idx], -status, nflg): return True
            return False
        
        res = f(0, 0, 1, False)
        f.cache_clear()
        return 0 if res else -1