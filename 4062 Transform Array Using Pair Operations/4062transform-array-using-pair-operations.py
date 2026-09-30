class Solution(object):
    def canTransform(self, source, target):
        return sum(source) == sum(target)