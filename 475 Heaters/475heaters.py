from typing import List

class Solution:
    def findRadius(self, houses: List[int], heaters: List[int]) -> int:
        houses.sort()
        heaters.sort()
        
        ans = 0
        i = 0  # index for heaters
        
        for house in houses:
            # Move to the next heater if it's closer
            while i + 1 < len(heaters) and house - heaters[i] > heaters[i + 1] - house:
                i += 1
            ans = max(ans, abs(heaters[i] - house))
        
        return ans
