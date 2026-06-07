class Solution:
    def countWordOccurrences(self, chunks: list[str], queries: list[str]) -> list[int]:

        s = ''.join(chunks)
        f = {}
        for w in re.findall(r'[a-z]+(?:-[a-z]+)*', s):
            f[w] = f.get(w, 0) + 1
        return [f.get(q, 0) for q in queries]