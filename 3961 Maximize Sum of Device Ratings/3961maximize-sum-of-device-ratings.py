class Solution:
    def maxRatings(self, units: List[List[int]]) -> int:
        m = len(units)
        n = len(units[0])

        if n == 1:
            return sum(row[0] for row in units)

        total_second = 0
        min_second = float("inf")
        global_min = float("inf")

        for row in units:
            first = float("inf")
            second = float("inf")

            for x in row:
                if x < first:
                    second = first
                    first = x
                elif x < second:
                    second = x

            global_min = min(global_min, first)
            total_second += second
            min_second = min(min_second, second)

        return total_second - min_second + global_min