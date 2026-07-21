from typing import List
from collections import defaultdict, deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        L = len(beginWord)
        graph = defaultdict(list)

        # Build pattern map
        for word in wordList:
            for i in range(L):
                pattern = word[:i] + "*" + word[i + 1:]
                graph[pattern].append(word)

        queue = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:
            word, level = queue.popleft()

            if word == endWord:
                return level

            for i in range(L):
                pattern = word[:i] + "*" + word[i + 1:]

                for nxt in graph[pattern]:
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, level + 1))

                # Avoid processing the same pattern again
                graph[pattern] = []

        return 0