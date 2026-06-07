class Solution(object):
    def countLocalMaximums(self, matrix):
        n, m = len(matrix), len(matrix[0])
        LC = m.bit_length()
        row_st = [[row[:] for row in matrix]]
        for j in range(1, LC):
            h = 1 << (j - 1)
            width = m - (1 << j) + 1
            if width <= 0:
                break
            prev = row_st[j-1]
            row_st.append([[max(prev[r][c], prev[r][c+h]) for c in range(width)] for r in range(n)])

        def row_query(r, c1, c2):
            lc = (c2 - c1 + 1).bit_length() - 1
            return max(row_st[lc][r][c1], row_st[lc][r][c2 - (1 << lc) + 1])

        count = 0
        for r in range(n):
            for c in range(m):
                x = matrix[r][c]
                if x == 0:
                    continue
                r1, r2 = max(0, r - x), min(n - 1, r + x)
                c1, c2 = max(0, c - x), min(m - 1, c + x)
                local_max = True
                for nr in range(r1, r2 + 1):
                    if abs(nr - r) == x:
                        ic1 = c1 + (c1 == c - x)
                        ic2 = c2 - (c2 == c + x)
                        if ic1 > ic2:
                            continue
                        if row_query(nr, ic1, ic2) > x:
                            local_max = False
                            break
                    else:
                        if row_query(nr, c1, c2) > x:
                            local_max = False
                            break
                if local_max:
                    count += 1
        return count