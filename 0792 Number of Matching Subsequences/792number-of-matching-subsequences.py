from collections import defaultdict
import bisect

class Solution:
    def numMatchingSubseq(self, s: str, words: list[str]) -> int:
        # Preprocess positions of each character in s
        pos = defaultdict(list)
        for i, c in enumerate(s):
            pos[c].append(i)
        
        def is_subseq(word):
            curr = -1
            for c in word:
                if c not in pos:
                    return False
                i = bisect.bisect_right(pos[c], curr)
                if i == len(pos[c]):
                    return False
                curr = pos[c][i]
            return True
        
        count = 0
        for w in words:
            if is_subseq(w):
                count += 1
        return count
