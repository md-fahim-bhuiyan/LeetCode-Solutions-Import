class Solution:
    def beautifulArray(self, n):
        arr = [1]
        while len(arr) < n:
            odds = [x*2 - 1 for x in arr if x*2 - 1 <= n]
            evens = [x*2 for x in arr if x*2 <= n]
            arr = odds + evens
        return arr
