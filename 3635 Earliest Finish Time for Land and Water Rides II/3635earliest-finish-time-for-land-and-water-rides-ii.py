from typing import List

class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        
        def get_best_time(start1, dur1, start2, dur2):
            n = len(start1)
            m = len(start2)
            
            # Group and sort the second category rides by their start times
            rides2 = sorted(zip(start2, dur2), key=lambda x: x[0])
            
            # Precompute prefix minimums of duration for rides2
            # pref_min_dur[k] will store the min duration among the first k rides in rides2
            pref_min_dur = [float('inf')] * (m + 1)
            for k in range(m):
                pref_min_dur[k + 1] = min(pref_min_dur[k], rides2[k][1])
                
            # Precompute suffix minimums of (startTime + duration) for rides2
            suff_min_total = [float('inf')] * (m + 1)
            for k in range(m - 1, -1, -1):
                suff_min_total[k] = min(suff_min_total[k + 1], rides2[k][0] + rides2[k][1])
                
            ans = float('inf')
            
            # Extract just the start times to perform binary search (two-pointer style or manual loop)
            # Since we iterate over rides1, we can use a binary search to find the transition point
            import bisect
            start2_sorted = [r[0] for r in rides2]
            
            for i in range(n):
                f1 = start1[i] + dur1[i]
                
                # Find how many rides in rides2 start <= f1
                # idx is the number of rides that open before or at f1
                idx = bisect.bisect_right(start2_sorted, f1)
                
                # Case 1: Ride 2 is already open when Ride 1 finishes (rides2[0...idx-1])
                if idx > 0:
                    ans = min(ans, f1 + pref_min_dur[idx])
                    
                # Case 2: Ride 2 opens after Ride 1 finishes (rides2[idx...m-1])
                if idx < m:
                    ans = min(ans, suff_min_total[idx])
                    
            return ans

        # Scenario 1: Land ride first, then Water ride
        ans1 = get_best_time(landStartTime, landDuration, waterStartTime, waterDuration)
        
        # Scenario 2: Water ride first, then Land ride
        ans2 = get_best_time(waterStartTime, waterDuration, landStartTime, landDuration)
        
        return min(ans1, ans2)
