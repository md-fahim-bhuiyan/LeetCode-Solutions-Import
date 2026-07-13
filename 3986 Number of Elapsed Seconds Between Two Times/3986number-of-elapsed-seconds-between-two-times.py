class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        def get_total_seconds(time_str: str) -> int:
            h, m, s = map(int, time_str.split(':'))
            return h * 3600 + m * 60 + s
            
        return get_total_seconds(endTime) - get_total_seconds(startTime)