import random
from collections import defaultdict

class Solution:
    def findSecretWord(self, words: list[str], master: 'Master') -> None:
        def match(w1, w2):
            return sum(c1 == c2 for c1, c2 in zip(w1, w2))

        for _ in range(30):
            best_word = None
            min_max_group = float("inf")
            
            for w in words:
                groups = defaultdict(int)
                for x in words:
                    groups[match(w, x)] += 1
                worst_group_size = max(groups.values())
                
                if worst_group_size < min_max_group:
                    min_max_group = worst_group_size
                    best_word = w
            
            matches = master.guess(best_word)
            if matches == 6:
                return
            words = [w for w in words if match(best_word, w) == matches]
