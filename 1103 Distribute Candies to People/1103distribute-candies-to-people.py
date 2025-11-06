class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        res = [0] * num_people
        i = 0
        give = 1
        while candies > 0:
            res[i % num_people] += min(give, candies)
            candies -= give
            give += 1
            i += 1
        return res
