class Solution:
    def makeParityAlternating(self, nums: List[int]) -> List[int]:
        n = len(nums)
        
        ops0 = 0
        ops1 = 0
        for i in range(n):
            if nums[i] % 2 != i % 2:
                ops0 += 1
            if nums[i] % 2 == i % 2:
                ops1 += 1
                
        def get_min_spread(pattern: int) -> int:
            candidates = []
            for i in range(n):
                target_parity = (i + pattern) % 2
                if nums[i] % 2 == target_parity:
                    candidates.append((nums[i], i))
                else:
                    candidates.append((nums[i] - 1, i))
                    candidates.append((nums[i] + 1, i))
            
            candidates.sort(key=lambda x: x[0])
            
            counts = [0] * n
            matched = 0
            min_spread = float('inf')
            left = 0
            
            for right in range(len(candidates)):
                val, idx = candidates[right]
                if counts[idx] == 0:
                    matched += 1
                counts[idx] += 1
                
                while matched == n:
                    min_spread = min(min_spread, candidates[right][0] - candidates[left][0])
                    left_idx = candidates[left][1]
                    counts[left_idx] -= 1
                    if counts[left_idx] == 0:
                        matched -= 1
                    left += 1
                    
            return int(min_spread)
            
        ans_ops = min(ops0, ops1)
        ans_spread = float('inf')
        
        if ops0 == ans_ops:
            ans_spread = min(ans_spread, get_min_spread(0))
        if ops1 == ans_ops:
            ans_spread = min(ans_spread, get_min_spread(1))
            
        return [ans_ops, int(ans_spread)]
        