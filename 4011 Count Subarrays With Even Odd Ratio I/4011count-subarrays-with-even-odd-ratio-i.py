class FenwickTree:
    def __init__(self, size: int):
        self.size = size
        self.tree = [0] * (size + 1)
        
    def add(self, idx: int, delta: int):
        while idx <= self.size:
            self.tree[idx] += delta
            idx += idx & (-idx)
            
    def query(self, idx: int) -> int:
        s = 0
        while idx > 0:
            s += self.tree[idx]
            idx -= idx & (-idx)
        return s
        
    def query_range(self, l: int, r: int) -> int:
        if l > r:
            return 0
        return self.query(r) - self.query(l - 1)


class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        n = len(nums)
        
        # 1. Compute prefix sums of transformed weights
        P = [0] * (n + 1)
        for i in range(n):
            val = b if nums[i] % 2 == 0 else -a
            P[i + 1] = P[i] + val
            
        # 2. Coordinate compression for prefix sum values
        sorted_P = sorted(list(set(P)))
        rank = {v: i + 1 for i, v in enumerate(sorted_P)}
        num_ranks = len(sorted_P)
        
        bit = FenwickTree(num_ranks)
        
        last_odd = -1
        inserted_up_to = -1
        ans = 0
        
        # 3. Iterate over all right endpoints j
        for j in range(n):
            if nums[j] % 2 != 0:
                last_odd = j
                
            if last_odd != -1:
                # Add all P[i] for i <= last_odd into the Fenwick Tree
                while inserted_up_to < last_odd:
                    inserted_up_to += 1
                    bit.add(rank[P[inserted_up_to]], 1)
                    
                target_rank = rank[P[j + 1]]
                # Count i <= last_odd such that P[i] >= P[j + 1]
                ans += bit.query_range(target_rank, num_ranks)
                
        return ans