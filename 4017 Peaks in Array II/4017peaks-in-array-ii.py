class Solution:
    def countOfPeaks(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        
        def g(d: int) -> int:
            return (d * (d - 1)) // 2 if d > 0 else 0

        def is_peak(i: int) -> bool:
            return 0 < i < n - 1 and nums[i] > nums[i - 1] and nums[i] > nums[i + 1]

        tree_count = [0] * (4 * n)
        tree_first = [-1] * (4 * n)
        tree_last = [-1] * (4 * n)
        tree_mid_sum = [0] * (4 * n)

        def merge_nodes(c1, f1, l1, m1, c2, f2, l2, m2):
            if c1 == 0:
                return c2, f2, l2, m2
            if c2 == 0:
                return c1, f1, l1, m1
            return c1 + c2, f1, l2, m1 + m2 + g(f2 - l1)

        def build(node, l, r):
            if l == r:
                if is_peak(l):
                    tree_count[node] = 1
                    tree_first[node] = l
                    tree_last[node] = l
                    tree_mid_sum[node] = 0
                else:
                    tree_count[node] = 0
                    tree_first[node] = -1
                    tree_last[node] = -1
                    tree_mid_sum[node] = 0
                return
            
            mid = (l + r) // 2
            build(2 * node, l, mid)
            build(2 * node + 1, mid + 1, r)
            
            c, f, lst, m = merge_nodes(
                tree_count[2 * node], tree_first[2 * node], tree_last[2 * node], tree_mid_sum[2 * node],
                tree_count[2 * node + 1], tree_first[2 * node + 1], tree_last[2 * node + 1], tree_mid_sum[2 * node + 1]
            )
            tree_count[node], tree_first[node], tree_last[node], tree_mid_sum[node] = c, f, lst, m

        def update(node, l, r, idx):
            if l == r:
                if is_peak(l):
                    tree_count[node] = 1
                    tree_first[node] = l
                    tree_last[node] = l
                    tree_mid_sum[node] = 0
                else:
                    tree_count[node] = 0
                    tree_first[node] = -1
                    tree_last[node] = -1
                    tree_mid_sum[node] = 0
                return
            
            mid = (l + r) // 2
            if idx <= mid:
                update(2 * node, l, mid, idx)
            else:
                update(2 * node + 1, mid + 1, r, idx)
                
            c, f, lst, m = merge_nodes(
                tree_count[2 * node], tree_first[2 * node], tree_last[2 * node], tree_mid_sum[2 * node],
                tree_count[2 * node + 1], tree_first[2 * node + 1], tree_last[2 * node + 1], tree_mid_sum[2 * node + 1]
            )
            tree_count[node], tree_first[node], tree_last[node], tree_mid_sum[node] = c, f, lst, m

        def query(node, l, r, ql, qr):
            if ql <= l and r <= qr:
                return tree_count[node], tree_first[node], tree_last[node], tree_mid_sum[node]
            
            mid = (l + r) // 2
            if qr <= mid:
                return query(2 * node, l, mid, ql, qr)
            if ql > mid:
                return query(2 * node + 1, mid + 1, r, ql, qr)
            
            left_res = query(2 * node, l, mid, ql, qr)
            right_res = query(2 * node + 1, mid + 1, r, ql, qr)
            return merge_nodes(*left_res, *right_res)

        build(1, 0, n - 1)
        
        ans = []
        for q in queries:
            if q[0] == 1:
                ql, qr = q[1], q[2]
                if qr - ql < 2:
                    ans.append(0)
                    continue
                
                cnt, p1, pm, mid_bad = query(1, 0, n - 1, ql + 1, qr - 1)
                if cnt == 0:
                    ans.append(0)
                else:
                    left_bad = g(p1 - ql)
                    right_bad = g(qr - pm)
                    total_subarrays = g(qr - ql)
                    ans.append(total_subarrays - (left_bad + mid_bad + right_bad))
            else:
                idx, val = q[1], q[2]
                if nums[idx] == val:
                    continue
                nums[idx] = val
                for i in (idx - 1, idx, idx + 1):
                    if 0 < i < n - 1:
                        update(1, 0, n - 1, i)
                        
        return ans
        