class Solution:
    def canRemoveAll(self, types: list[int], colors: list[int], groupSize: list[int]) -> bool:
        st = []
        for t, c in zip(types, colors):
            x = (t, c)
            if st and st[-1][0] == x:
                st[-1][1] += 1
            else:
                st.append([x, 1])
            if st[-1][1] == groupSize[t]:
                st.pop()
        return not st