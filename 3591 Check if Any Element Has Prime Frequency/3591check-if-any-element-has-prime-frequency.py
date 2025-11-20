from collections import Counter

class Solution:
    def checkPrimeFrequency(self, nums):
        for cnt in Counter(nums).values():
            if cnt > 1:
                if cnt < 4:
                    return True
                if cnt % 2 and cnt % 3:
                    i, lim = 5, int(cnt ** 0.5)
                    while i <= lim and cnt % i and cnt % (i + 2):
                        i += 6
                    if i > lim:
                        return True
        return False