class Solution:
    def minMergeCost(self, lists: List[List[int]]) -> int:
        n = len(lists)

        
        mask_lens = [0] * (1 << n)
        maks_medians = [0] * (1 << n)

        for mask in range(1, 1 << n):
            res = []
            for i in range(n):
                if mask & (1 << i):
                    res.extend(lists[i])
            res.sort()
            mask_lens[mask] = len(res)
            maks_medians[mask] = res[(len(res) - 1) // 2]
        # print(mask_lens)
        # print(maks_medians)

        f = [inf] * (1 << n)
        f[0] = 0
        for i in range(n):
            f[1 << i] = 0
        
        for mask in range(1, 1 << n):
            son1 = (mask - 1) & mask
            while son1:
                son2 = mask ^ son1
                cost = (f[son1] + f[son2] + mask_lens[son1] + mask_lens[son2] + abs(maks_medians[son1] - maks_medians[son2]))
                if son1 < son2 and cost < f[mask]:
                    f[mask] = cost
                son1 = (son1 - 1) & mask
        return f[-1]