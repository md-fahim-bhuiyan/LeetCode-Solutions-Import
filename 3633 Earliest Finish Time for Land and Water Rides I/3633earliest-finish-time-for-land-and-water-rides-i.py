from typing import List

class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        ans = float('inf')
        
        # Iterate through every possible combination of land and water rides
        for i in range(len(landStartTime)):
            for j in range(len(waterStartTime)):
                
                # Case 1: Land ride first, then Water ride
                finish_land = landStartTime[i] + landDuration[i]
                start_water = max(finish_land, waterStartTime[j])
                finish_both_lw = start_water + waterDuration[j]
                
                # Case 2: Water ride first, then Land ride
                finish_water = waterStartTime[j] + waterDuration[j]
                start_land = max(finish_water, landStartTime[i])
                finish_both_wl = start_land + landDuration[i]
                
                # Track the minimum finish time found so far
                ans = min(ans, finish_both_lw, finish_both_wl)
                
        return ans
