class Solution(object):
    def countStaircase(self, nums):
        n = len(nums)
        ans = 0

        for left in range(n):
            position = {}
            freq = []
            mismatches = 0

            for right in range(left, n):
                x = nums[right]

                if x not in position:
                    pos = len(freq) + 1
                    position[x] = pos
                    freq.append(1)

                    if pos != 1:
                        mismatches += 1
                else:
                    pos = position[x]
                    old_freq = freq[pos - 1]

                    if old_freq != pos:
                        mismatches -= 1

                    freq[pos - 1] = old_freq + 1

                    if old_freq + 1 != pos:
                        mismatches += 1

                if mismatches == 0:
                    ans += 1

        return ans