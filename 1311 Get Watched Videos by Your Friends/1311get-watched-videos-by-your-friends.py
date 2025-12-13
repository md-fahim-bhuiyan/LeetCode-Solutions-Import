from collections import deque, Counter

class Solution:
    def watchedVideosByFriends(self, watchedVideos, friends, id: int, level: int) -> list[str]:
        n = len(watchedVideos)
        visited = [False] * n
        queue = deque([id])
        visited[id] = True
        current_level = 0

        # BFS to reach the target level
        while queue and current_level < level:
            for _ in range(len(queue)):
                person = queue.popleft()
                for f in friends[person]:
                    if not visited[f]:
                        visited[f] = True
                        queue.append(f)
            current_level += 1

        # Now queue contains all people at the target level
        counter = Counter()
        for person in queue:
            counter.update(watchedVideos[person])

        # Sort by frequency, then alphabetically
        return sorted(counter.keys(), key=lambda x: (counter[x], x))
