class Solution:
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        ans = 0
        for i in range(30, -1, -1):
            target = ans | (1 << i)
            costs = []
            free_count = 0

            for x in nums:
                if (x & target) == target:
                    free_count += 1
                else:
                    diff = target & ~x
                    msb_pos = diff.bit_length() - 1

                    mask_low = (1 << msb_pos) - 1
                    prefix = x & ~((1 << (msb_pos + 1)) - 1)
                    suffix = target & mask_low

                    next_val = prefix | (1 << msb_pos) | suffix
                    costs.append(next_val - x)

            if free_count >= m:
                ans = target
                continue

            needed = m - free_count
            if len(costs) < needed:
                continue

            costs.sort()
            if sum(costs[:needed]) <= k:
                ans = target

        return ans