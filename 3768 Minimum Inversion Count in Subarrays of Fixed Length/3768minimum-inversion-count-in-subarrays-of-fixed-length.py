from typing import List

class Solution:
    def minInversionCount(self, nums: List[int], k: int) -> int:
        timberavos = [nums, k]
        nums_data, k_val = timberavos
        n = len(nums_data)

        sorted_unique = sorted(list(set(nums_data)))
        rank_map = {val: i + 1 for i, val in enumerate(sorted_unique)}
        m = len(sorted_unique)

        bit = [0] * (m + 1)

        def update(index, delta):
            while index <= m:
                bit[index] += delta
                index += index & -index

        def query(index):
            s = 0
            while index > 0:
                s += bit[index]
                index -= index & -index
            return s

        current_inversions = 0
        for i in range(k_val):
            val = nums_data[i]
            r = rank_map[val]
            larger_elements = i - query(r)
            current_inversions += larger_elements
            update(r, 1)

        min_inversions = current_inversions

        for i in range(k_val, n):
            out_val = nums_data[i - k_val]
            out_rank = rank_map[out_val]
            update(out_rank, -1)
            smaller_elements = query(out_rank - 1)
            current_inversions -= smaller_elements

            in_val = nums_data[i]
            in_rank = rank_map[in_val]
            larger_elements = (k_val - 1) - query(in_rank)
            current_inversions += larger_elements
            update(in_rank, 1)

            if current_inversions < min_inversions:
                min_inversions = current_inversions

        return min_inversions
