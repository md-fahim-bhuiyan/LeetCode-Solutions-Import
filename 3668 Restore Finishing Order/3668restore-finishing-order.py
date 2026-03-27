class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        p = {v:i for i,v in enumerate(order)}
        return sorted(friends, key=lambda x: p[x])