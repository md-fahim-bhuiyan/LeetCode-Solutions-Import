class Solution:
    def elevatorRequests(self, n: int, start: int, requests: list[list[int]]) -> int:
        m = len(requests)
        FULL_MASK = (1 << m) - 1
        min_time_at_state = {}       
        for i in range(m):
            arr, fl = requests[i]
            t = max(abs(start - fl), arr)
            mask = 1 << i
            min_time_at_state[(mask, i)] = t
        for mask in range(1, 1 << m):
            for i in range(m):
                if not (mask & (1 << i)):
                    continue
                cur_t = min_time_at_state.get((mask, i), float('inf'))
                if cur_t == float('inf'):
                    continue               
                cur_fl = requests[i][1]
                for j in range(m):
                    if not (mask & (1 << j)):
                        arr_j, fl_j = requests[j]
                        next_t = max(cur_t + abs(cur_fl - fl_j), arr_j)
                        next_mask = mask | (1 << j)
                        if next_t < min_time_at_state.get((next_mask, j), float('inf')):
                            min_time_at_state[(next_mask, j)] = next_t
        ans = float('inf')
        for i in range(m):
            ans = min(ans, min_time_at_state.get((FULL_MASK, i), float('inf')))
        return ans