class Solution:
    def busyStudent(self, startTime, endTime, queryTime):
        ans = 0
        for s, e in zip(startTime, endTime):
            if s <= queryTime <= e:
                ans += 1
        return ans
