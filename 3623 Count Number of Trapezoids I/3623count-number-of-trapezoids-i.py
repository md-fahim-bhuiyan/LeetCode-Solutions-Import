from collections import defaultdict

MOD = 10**9 + 7

class Solution:
    def countTrapezoids(self, points: list[list[int]]) -> int:
        y_map = defaultdict(list)
        
        for x, y in points:
            y_map[y].append(x)

        pair_counts = []
        
        for y, xs in y_map.items():
            n = len(xs)
            if n >= 2:
                pairs = n * (n - 1) // 2
                pair_counts.append(pairs)

        # Let’s apply the combinatorics trick
        total = sum(pair_counts) % MOD
        total_square = total * total % MOD
        sum_of_squares = sum((x * x) % MOD for x in pair_counts) % MOD

        # total_trapezoids = (total^2 - sum(p^2)) / 2
        result = (total_square - sum_of_squares + MOD) % MOD
        result = result * pow(2, MOD - 2, MOD) % MOD  # Use modular inverse of 2

        return result
