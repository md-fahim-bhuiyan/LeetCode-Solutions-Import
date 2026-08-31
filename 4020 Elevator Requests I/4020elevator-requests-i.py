class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        total_time = 0
        curr = 0
        for req in requests:
            total_time += abs(req - curr)
            curr = req
        return total_time