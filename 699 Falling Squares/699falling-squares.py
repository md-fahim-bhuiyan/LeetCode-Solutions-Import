class Solution:
    def fallingSquares(self, positions: list[list[int]]) -> list[int]:
        intervals = []  # store tuples: (left, right, height)
        result = []
        max_height = 0

        for left, size in positions:
            right = left + size
            base_height = 0

            # find the maximum height among overlapping intervals
            for l, r, h in intervals:
                if r > left and l < right:  # overlap
                    base_height = max(base_height, h)

            cur_height = base_height + size
            intervals.append((left, right, cur_height))
            max_height = max(max_height, cur_height)
            result.append(max_height)

        return result
