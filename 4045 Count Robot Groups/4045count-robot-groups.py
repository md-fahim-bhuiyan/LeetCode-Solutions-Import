class Solution:
    def countGroups(self, position: list[int], speed: list[int], distance: int) -> int:
        n = len(position)
        if n == 0:
            return 0
        groups = 1
        current_v = speed[-1]
        for i in range(n - 2, -1, -1):
            if position[i + 1] - position[i] <= distance:
                continue
            if speed[i] <= current_v:
                groups += 1
                current_v = speed[i]               
        return groups