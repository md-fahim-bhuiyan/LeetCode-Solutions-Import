class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        avg = sum(nums)/ len(nums)
        present = set(nums)

        candidate = int(avg) + 1
        if candidate <=0:
            candidate =1

        while candidate in present:
            candidate += 1

        return candidate
        