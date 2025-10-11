class Solution:
    def scoreBalance(self, s: str) -> bool:
        scores = [ord(ch) - ord('a') + 1 for ch in s]
        total_sum = sum(scores)
        left_sum = 0
        for i in range(len(s) - 1):
            left_sum += scores[i]
            right_sum = total_sum - left_sum
            if left_sum == right_sum:
                return True
        return False