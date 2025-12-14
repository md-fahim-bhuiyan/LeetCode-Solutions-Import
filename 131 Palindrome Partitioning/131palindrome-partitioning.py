class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, part = [], []

        def is_pal(sub):
            return sub == sub[::-1]

        def backtrack(start):
            if start == len(s):
                res.append(part[:])
                return
            for end in range(start + 1, len(s) + 1):
                if is_pal(s[start:end]):
                    part.append(s[start:end])
                    backtrack(end)
                    part.pop()

        backtrack(0)
        return res
