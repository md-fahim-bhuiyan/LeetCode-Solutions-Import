class Solution:
    def findLexSmallestString(self, s: str, a: int, b: int) -> str:
        seen = set()
        ans = [s]

        def add(x: str) -> str:
            arr = list(x)
            for i in range(1, len(arr), 2):
                arr[i] = str((int(arr[i]) + a) % 10)
            return ''.join(arr)

        def rotate(x: str) -> str:
            n = len(x)
            return x[-b:] + x[:-b]

        def dfs(x: str):
            if x in seen:
                return
            seen.add(x)
            if x < ans[0]:
                ans[0] = x
            dfs(add(x))
            dfs(rotate(x))

        dfs(s)
        return ans[0]
