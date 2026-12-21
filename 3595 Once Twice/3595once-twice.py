class Solution:
    def onceTwice(self, nums: List[int]) -> List[int]:
        c = Counter(nums)
        ans = []
        print(c)
        for a, b in c.items():
            if b == 1:
                ans.insert(0, a)
            if b == 2:
                ans.insert(1, a)
        return ans