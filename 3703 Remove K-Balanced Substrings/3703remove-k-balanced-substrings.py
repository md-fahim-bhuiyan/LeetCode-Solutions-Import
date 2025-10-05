class Solution:
    def removeSubstring(self, s: str, k: int) -> str:
        st = []
        for ch in s:
            if st and st[-1][0] == ch:
                st[-1][1] += 1
            else:
                st.append([ch, 1])

            changed = True
            while changed:
                changed = False
                while len(st) >= 2 and st[-2][0] == '(' and st[-1][0] == ')' and st[-2][1] >= k and st[-1][1] >= k:
                    t = min(st[-2][1] // k, st[-1][1] // k) * k
                    st[-2][1] -= t
                    st[-1][1] -= t
                    if st[-1][1] == 0:
                        st.pop()
                    if len(st) >= 1 and st[-1][1] == 0:
                        st.pop()
                    if len(st) >= 2 and st[-1][0] == st[-2][0]:
                        st[-2][1] += st[-1][1]
                        st.pop()
                    changed = True
        return ''.join(c * cnt for c, cnt in st)