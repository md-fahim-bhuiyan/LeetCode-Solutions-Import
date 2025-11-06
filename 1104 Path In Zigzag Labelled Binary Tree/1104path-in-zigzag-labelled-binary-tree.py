class Solution:
    def pathInZigZagTree(self, label: int) -> list[int]:
        res = []
        level = 0
        while (1 << level) <= label:
            level += 1
        while label >= 1:
            res.append(label)
            level_max = (1 << level) - 1
            level_min = 1 << (level - 1)
            label = (level_max + level_min - label) // 2
            level -= 1
        return res[::-1]
