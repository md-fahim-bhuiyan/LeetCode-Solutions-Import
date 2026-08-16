class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        max_green = max(lights)
        max_wait = 0
        for t in arrivalTime:
            r = t % period
            if r >= max_green:
                wait = period - r
                if wait > max_wait:
                    max_wait = wait       
        return max_wait