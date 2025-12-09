class Solution:
    def finalPrices(self, prices):
        n = len(prices)
        ans = prices[:]
        stack = []
        for i in range(n):
            while stack and prices[i] <= prices[stack[-1]]:
                j = stack.pop()
                ans[j] = prices[j] - prices[i]
            stack.append(i)
        return ans
