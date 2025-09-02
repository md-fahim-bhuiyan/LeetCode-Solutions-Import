from typing import List
from functools import lru_cache

class Solution:
    def shoppingOffers(self, price: List[int], special: List[List[int]], needs: List[int]) -> int:
        n = len(price)
        
        # Filter out specials that are useless (more items than needed)
        filtered_special = []
        for offer in special:
            if all(offer[i] <= needs[i] for i in range(n)):
                filtered_special.append(offer)
        
        @lru_cache(None)
        def dfs(current_needs):
            # Base case: buy items directly without any special
            min_cost = sum(current_needs[i] * price[i] for i in range(n))
            
            # Try every special offer
            for offer in filtered_special:
                new_needs = []
                for i in range(n):
                    if offer[i] > current_needs[i]:
                        break  # Cannot use this offer
                    new_needs.append(current_needs[i] - offer[i])
                else:
                    # Valid offer, recurse
                    min_cost = min(min_cost, offer[-1] + dfs(tuple(new_needs)))
            return min_cost
        
        return dfs(tuple(needs))
