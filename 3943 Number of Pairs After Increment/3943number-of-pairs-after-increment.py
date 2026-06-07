class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], queries: List[List[int]]) -> List[int]:
        freq1 = {}
        for x in nums1:
            freq1[x] = freq1.get(x, 0) + 1
            
        M = len(nums2)
        B = int(M ** 0.5) + 1
        num_blocks = (M + B - 1) // B
        
        blocks = [{} for _ in range(num_blocks)]
        for i, val in enumerate(nums2):
            b_dict = blocks[i // B]
            b_dict[val] = b_dict.get(val, 0) + 1
            
        lazy = [0] * num_blocks
        memo = [{} for _ in range(num_blocks)]
        
        ans = []
        
        for q in queries:
            if q[0] == 1:
                x, y, val = q[1], q[2], q[3]
                start_block = x // B
                end_block = y // B
                
                if start_block == end_block:
                    memo[start_block].clear()
                    b_dict = blocks[start_block]
                    for i in range(x, y + 1):
                        old_val = nums2[i]
                        if b_dict[old_val] == 1:
                            del b_dict[old_val]
                        else:
                            b_dict[old_val] -= 1
                        nums2[i] += val
                        b_dict[nums2[i]] = b_dict.get(nums2[i], 0) + 1
                else:
                    memo[start_block].clear()
                    b_dict = blocks[start_block]
                    for i in range(x, (start_block + 1) * B):
                        old_val = nums2[i]
                        if b_dict[old_val] == 1:
                            del b_dict[old_val]
                        else:
                            b_dict[old_val] -= 1
                        nums2[i] += val
                        b_dict[nums2[i]] = b_dict.get(nums2[i], 0) + 1
                        
                    for b in range(start_block + 1, end_block):
                        lazy[b] += val
                        
                    memo[end_block].clear()
                    b_dict = blocks[end_block]
                    for i in range(end_block * B, y + 1):
                        old_val = nums2[i]
                        if b_dict[old_val] == 1:
                            del b_dict[old_val]
                        else:
                            b_dict[old_val] -= 1
                        nums2[i] += val
                        b_dict[nums2[i]] = b_dict.get(nums2[i], 0) + 1
            else:
                tot = q[1]
                res = 0
                for b in range(num_blocks):
                    T = tot - lazy[b]
                    if T in memo[b]:
                        res += memo[b][T]
                    else:
                        sub_res = 0
                        bb = blocks[b]
                        if len(bb) < len(freq1):
                            for v, count in bb.items():
                                c2 = freq1.get(T - v, 0)
                                if c2:
                                    sub_res += count * c2
                        else:
                            for u, count in freq1.items():
                                c2 = bb.get(T - u, 0)
                                if c2:
                                    sub_res += count * c2
                        memo[b][T] = sub_res
                        res += sub_res
                ans.append(res)
        return ans