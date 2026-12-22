class Solution:
    def maxCount(self, banned: List[int], n: int, max_sum: int) -> int:
        # step 1, find the initial sum
        k = min(n, int((-1 + math.sqrt(1 + 8 * max_sum)) / 2))
        current_sum = int(k * (k + 1) / 2)
        count = k

        # step 2, remove the banned numbers from sum
        banned_set = set(banned)
        for b in banned_set:
            if b <= k:
                current_sum -= b
                count -= 1

        # step 3, add non banned numbers to the sum until
        # we exceed max_sum, or run out of numbers
        for i in range(k + 1, n + 1):
            if current_sum + i > max_sum:
                return count

            if i not in banned_set:
                current_sum += i
                count += 1

        return count