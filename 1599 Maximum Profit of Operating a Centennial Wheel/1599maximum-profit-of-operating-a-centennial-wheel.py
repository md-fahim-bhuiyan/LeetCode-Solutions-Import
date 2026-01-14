class Solution:
    def minOperationsMaxProfit(self, customers: list[int], boardingCost: int, runningCost: int) -> int:
        waiting = 0
        profit = 0
        max_profit = 0
        rotate = 0
        max_rotate = -1
        i = 0
        
        while waiting > 0 or i < len(customers):
            if i < len(customers):
                waiting += customers[i]
                i += 1
            
            new_onboard = min(waiting, 4)
            waiting -= new_onboard
            profit += new_onboard * boardingCost - runningCost
            rotate += 1
            
            if profit > max_profit:
                max_profit = profit
                max_rotate = rotate
                
        return max_rotate