from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        max_f = max(f for f, _ in items)
        cnt = [0] * (max_f + 1)
        for f, _ in items:
            cnt[f] += 1

        # deg_plus[f] = number of other items whose factor is a multiple of f
        deg_plus = [0] * (max_f + 1)
        for f in range(1, max_f + 1):
            total = -1  # exclude self
            for mult in range(f, max_f + 1, f):
                total += cnt[mult]
            deg_plus[f] = max(0, total)

        # Each entry: (2 * cost_per_item, cost, value, max_count)
        # max_count == -1 represents unlimited copies
        options = []
        for f, p in items:
            d = deg_plus[f]
            if d > 0:
                options.append((p, p, 2, d))
            options.append((2 * p, p, 1, -1))

        options.sort(key=lambda x: x[0])

        total_items = 0
        rem_budget = budget

        for _, cost, val, max_cnt in options:
            if cost > rem_budget:
                continue
            if max_cnt == -1:
                take = rem_budget // cost
            else:
                take = min(max_cnt, rem_budget // cost)
            total_items += take * val
            rem_budget -= take * cost

        return total_items