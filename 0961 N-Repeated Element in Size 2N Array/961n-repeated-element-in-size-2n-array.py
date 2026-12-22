class Solution:
    def repeatedNTimes(self, nums: List[int]) -> int:
        counts = Counter(nums)
        most_common_element = counts.most_common(1)[0][0]
        return most_common_element
