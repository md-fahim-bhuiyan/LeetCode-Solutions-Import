class TrieNode:
    def __init__(self):
        self.children = [None, None]
        self.count = 0

class Solution:
    def countPairs(self, nums: list[int], low: int, high: int) -> int:
        self.root = TrieNode()
        self.kHeight = 14
        ans = 0
        
        for num in nums:
            ans += self._get_count(num, high + 1) - self._get_count(num, low)
            self._insert(num)
            
        return ans

    def _insert(self, num: int):
        node = self.root
        for i in range(self.kHeight, -1, -1):
            bit = (num >> i) & 1
            if not node.children[bit]:
                node.children[bit] = TrieNode()
            node = node.children[bit]
            node.count += 1

    def _get_count(self, num: int, limit: int) -> int:
        count = 0
        node = self.root
        for i in range(self.kHeight, -1, -1):
            if not node:
                break
            bit = (num >> i) & 1
            bit_limit = (limit >> i) & 1
            
            if bit_limit == 1:
                if node.children[bit]:
                    count += node.children[bit].count
                node = node.children[bit ^ 1]
            else:
                node = node.children[bit]
        return count