class Solution:
    def averageWaitingTime(self, customers: list[list[int]]) -> float:
        total_wait = 0.0
        curr_time = 0.0
        
        for arrival, time_needed in customers:
            curr_time = max(curr_time, float(arrival)) + time_needed
            total_wait += curr_time - arrival
            
        return total_wait / len(customers)