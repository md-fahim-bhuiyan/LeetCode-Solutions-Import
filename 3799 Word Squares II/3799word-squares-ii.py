class Solution:
    def wordSquares(self, words: List[str]) -> List[List[str]]:
        n = len(words)
        ans = []
        for t in range(n):
            for l in range(n):
                if l == t or words[t][0] != words[l][0]:
                    continue
                for r in range(n):
                    if r == t or r == l or words[t][3] != words[r][0]:
                        continue
                    for b in range(n):
                        if b == t or b == l or b == r or words[b][0] != words[l][3] or words[b][3] != words[r][3]:
                            continue
                        ans.append((words[t], words[l], words[r], words[b]))
        ans.sort()
        return ans
                        