class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        level = x
        time_left = t
        while level < 100:
            cost = fastRate if level < 70 else slowRate
            if time_left >= cost:
                time_left -= cost
                level += 1
            else:
                break
        return level