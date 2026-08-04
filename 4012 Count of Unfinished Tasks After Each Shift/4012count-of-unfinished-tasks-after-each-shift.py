class Solution:
    def countTasks(self, tasks: List[int], shifts: List[int]) -> List[int]:
        n = len(tasks)
        m = len(shifts)
        ans = [0] * m
    
        prefix = tasks[:]
        for i in range(1, n):
            prefix[i] += prefix[i-1]
    
        i = 0
        rem = tasks[0]
    
        for j in range(m):
            T = shifts[j]
            if T < rem:
                rem -= T
                ans[j] = n - i
                continue
    
            T -= rem
            i += 1
            if i == n:
                i = 0
                rem = tasks[0]
                ans[j] = 0
                continue
    
            target = T + (prefix[i-1] if i > 0 else 0)
            idx = bisect.bisect_right(prefix, target, i)
            k = idx - 1
            if k >= i:
                T -= prefix[k] - (prefix[i-1] if i > 0 else 0)
                i = k + 1
    
            if i == n:
                i = 0
                rem = tasks[0]
                ans[j] = 0
            else:
                rem = tasks[i] - T
                ans[j] = n - i
    
        return ans