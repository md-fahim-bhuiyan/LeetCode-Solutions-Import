from typing import List
from collections import defaultdict
import heapq

class Solution:
    def maxSum(self, nums: List[int], k: int) -> int:
        
        class KSmall:
            # stores k smallest numbers and their sum
            def __init__(self):
                self.k = 0
                self.low = []      # max heap using negative values
                self.rest = []     # min heap
                self.low_size = 0
                self.rest_size = 0
                self.low_sum = 0
            
            def add(self, x):
                if self.low and x <= -self.low[0]:
                    heapq.heappush(self.low, -x)
                    self.low_size += 1
                    self.low_sum += x
                else:
                    heapq.heappush(self.rest, x)
                    self.rest_size += 1
                self.rebalance()
            
            def set_k(self, k):
                self.k = k
                self.rebalance()
            
            def rebalance(self):
                while self.low_size > self.k:
                    x = -heapq.heappop(self.low)
                    self.low_size -= 1
                    self.low_sum -= x
                    heapq.heappush(self.rest, x)
                    self.rest_size += 1
                
                while self.low_size < self.k and self.rest:
                    x = heapq.heappop(self.rest)
                    self.rest_size -= 1
                    heapq.heappush(self.low, -x)
                    self.low_size += 1
                    self.low_sum += x
                
                while self.low and self.rest and -self.low[0] > self.rest[0]:
                    a = -heapq.heappop(self.low)
                    b = heapq.heappop(self.rest)
                    self.low_sum += b - a
                    heapq.heappush(self.low, -b)
                    heapq.heappush(self.rest, a)
            
            def max_low(self):
                return -self.low[0]
            
            def next_low(self):
                return self.rest[0] if self.rest else None
        
        
        class KLarge:
            # stores k largest numbers and their sum
            def __init__(self, arr):
                self.k = 0
                self.high = []             # min heap of k largest
                self.rest = [-x for x in arr] # max heap using negative values
                heapq.heapify(self.rest)
                
                self.high_size = 0
                self.rest_size = len(arr)
                self.high_sum = 0
                
                self.high_count = defaultdict(int)
                self.del_high = defaultdict(int)
                self.del_rest = defaultdict(int)
            
            def prune_high(self):
                while self.high and self.del_high[self.high[0]] > 0:
                    x = self.high[0]
                    self.del_high[x] -= 1
                    heapq.heappop(self.high)
            
            def prune_rest(self):
                while self.rest and self.del_rest[-self.rest[0]] > 0:
                    x = -self.rest[0]
                    self.del_rest[x] -= 1
                    heapq.heappop(self.rest)
            
            def move_rest_to_high(self):
                self.prune_rest()
                x = -heapq.heappop(self.rest)
                self.rest_size -= 1
                
                heapq.heappush(self.high, x)
                self.high_size += 1
                self.high_sum += x
                self.high_count[x] += 1
            
            def move_high_to_rest(self):
                self.prune_high()
                x = heapq.heappop(self.high)
                self.high_count[x] -= 1
                self.high_size -= 1
                self.high_sum -= x
                
                heapq.heappush(self.rest, -x)
                self.rest_size += 1
            
            def set_k(self, k):
                self.k = k
                self.rebalance()
            
            def remove(self, x):
                if self.high_count[x] > 0:
                    self.high_count[x] -= 1
                    self.del_high[x] += 1
                    self.high_size -= 1
                    self.high_sum -= x
                    self.prune_high()
                else:
                    self.del_rest[x] += 1
                    self.rest_size -= 1
                    self.prune_rest()
                
                self.rebalance()
            
            def rebalance(self):
                while self.high_size > self.k:
                    self.move_high_to_rest()
                
                while self.high_size < self.k and self.rest_size > 0:
                    self.move_rest_to_high()
                
                self.prune_high()
                self.prune_rest()
                
                while self.high and self.rest and self.high[0] < -self.rest[0]:
                    self.prune_high()
                    self.prune_rest()
                    
                    if not self.high or not self.rest or self.high[0] >= -self.rest[0]:
                        break
                    
                    a = heapq.heappop(self.high)
                    b = -heapq.heappop(self.rest)
                    
                    self.high_count[a] -= 1
                    self.high_count[b] += 1
                    
                    self.high_sum += b - a
                    
                    heapq.heappush(self.high, b)
                    heapq.heappush(self.rest, -a)
            
            def min_high(self):
                self.prune_high()
                return self.high[0]
            
            def next_high(self):
                self.prune_rest()
                return -self.rest[0] if self.rest else None
        
        
        n = len(nums)
        ans = -10**30
        
        for left in range(n):
            inside = KSmall()
            outside = KLarge(nums)
            
            curr_sum = 0
            swaps = 0
            outside_size = n
            
            for right in range(left, n):
                x = nums[right]
                
                outside.remove(x)
                inside.add(x)
                
                curr_sum += x
                inside_size = right - left + 1
                outside_size -= 1
                
                max_swaps = min(k, inside_size, outside_size)
                
                if swaps > max_swaps:
                    swaps = max_swaps
                    inside.set_k(swaps)
                    outside.set_k(swaps)
                
                while swaps > 0 and inside.max_low() >= outside.min_high():
                    swaps -= 1
                    inside.set_k(swaps)
                    outside.set_k(swaps)
                
                while swaps < max_swaps:
                    low_inside = inside.next_low()
                    high_outside = outside.next_high()
                    
                    if low_inside is not None and high_outside is not None and low_inside < high_outside:
                        swaps += 1
                        inside.set_k(swaps)
                        outside.set_k(swaps)
                    else:
                        break
                
                best_sum = curr_sum + outside.high_sum - inside.low_sum
                ans = max(ans, best_sum)
        
        return ans


        #i use chatgpt in this question 