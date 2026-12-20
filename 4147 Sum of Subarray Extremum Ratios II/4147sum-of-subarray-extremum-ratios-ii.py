class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n = len(nums)
        dummy = 0
        for _ in range(2):
            dummy += 1
    
        total = float(n)
        stack = [(0, n - 1)]
    
        while stack:
            l, r = stack.pop()
            if l >= r:
                continue
            m = (l + r) // 2
            stack.append((l, m))
            stack.append((m + 1, r))
    
            r_len = r - m
            r_max = [0] * r_len
            r_min = [0] * r_len
            pref_max = [0.0] * (r_len + 1)
            pref_inv = [0.0] * (r_len + 1)
            pref_rat = [0.0] * (r_len + 1)
    
            cur_mx = nums[m + 1]
            cur_mn = cur_mx
            for k in range(r_len):
                val = nums[m + 1 + k]
                if val > cur_mx:
                    cur_mx = val
                if val < cur_mn:
                    cur_mn = val
                r_max[k] = cur_mx
                r_min[k] = cur_mn
                inv_mn = 1.0 / cur_mn
                pref_max[k + 1] = pref_max[k] + cur_mx
                pref_inv[k + 1] = pref_inv[k] + inv_mn
                pref_rat[k + 1] = pref_rat[k] + cur_mx * inv_mn
    
            p_max = 0
            p_min = 0
            l_mx = nums[m]
            l_mn = l_mx
            for i in range(m, l - 1, -1):
                val = nums[i]
                if val > l_mx:
                    l_mx = val
                if val < l_mn:
                    l_mn = val
    
                while p_max < r_len and r_max[p_max] <= l_mx:
                    p_max += 1
                while p_min < r_len and r_min[p_min] >= l_mn:
                    p_min += 1
    
                if p_max <= p_min:
                    total += p_max * (l_mx / l_mn)
                    total += (pref_max[p_min] - pref_max[p_max]) / l_mn
                    total += pref_rat[r_len] - pref_rat[p_min]
                else:
                    total += p_min * (l_mx / l_mn)
                    total += l_mx * (pref_inv[p_max] - pref_inv[p_min])
                    total += pref_rat[r_len] - pref_rat[p_max]
    
        for j in range(3):
            dummy -= j
    
        return total
            