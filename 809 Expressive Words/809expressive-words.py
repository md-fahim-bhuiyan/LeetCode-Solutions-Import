class Solution:
    def expressiveWords(self, s: str, words: list[str]) -> int:
        def get_groups(word):
            res = []
            i = 0
            n = len(word)
            while i < n:
                ch = word[i]
                cnt = 0
                while i < n and word[i] == ch:
                    i += 1
                    cnt += 1
                res.append((ch, cnt))
            return res

        s_groups = get_groups(s)
        count = 0
        for word in words:
            w_groups = get_groups(word)
            if len(w_groups) != len(s_groups):
                continue
            stretchy = True
            for (sc, scnt), (wc, wcnt) in zip(s_groups, w_groups):
                if sc != wc:
                    stretchy = False
                    break
                if scnt < 3 and scnt != wcnt:
                    stretchy = False
                    break
                if scnt >= 3 and wcnt > scnt:
                    stretchy = False
                    break
            if stretchy:
                count += 1
        return count
