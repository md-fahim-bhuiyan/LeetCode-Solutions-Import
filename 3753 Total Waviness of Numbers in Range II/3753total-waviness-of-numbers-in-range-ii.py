class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        
        def countWaviness(limit: int) -> int:
            if limit < 100:
                return 0
            
            s = str(limit)
            n = len(s)
            
            # Memoization table: (idx, prev_digit, prev_prev_digit, is_less, is_started)
            memo = {}
            
            def dp(idx, prev_digit, prev_prev_digit, is_less, is_started):
                # Base case: if we reach the end, there are no more digits to form peaks/valleys
                if idx == n:
                    return 1, 0  # 1 valid number formed, 0 additional waviness
                
                state = (idx, prev_digit, prev_prev_digit, is_less, is_started)
                if state in memo:
                    return memo[state]
                
                high = int(s[idx]) if not is_less else 9
                total_count = 0
                total_wave = 0
                
                for digit in range(high + 1):
                    next_is_less = is_less or (digit < high)
                    
                    if not is_started:
                        if digit == 0:
                            # Still placing leading zeros
                            cnt, wave = dp(idx + 1, -1, -1, next_is_less, False)
                            total_count += cnt
                            total_wave += wave
                        else:
                            # First non-zero digit placed
                            cnt, wave = dp(idx + 1, digit, -1, next_is_less, True)
                            total_count += cnt
                            total_wave += wave
                    else:
                        # We have already started forming the number.
                        # We can now check if `prev_digit` forms a peak or valley.
                        # Note: `prev_digit` can only be a peak/valley if `prev_prev_digit` is valid (not -1)
                        is_peak_or_valley = 0
                        if prev_prev_digit != -1:
                            if prev_digit > prev_prev_digit and prev_digit > digit:
                                is_peak_or_valley = 1  # Peak
                            elif prev_digit < prev_prev_digit and prev_digit < digit:
                                is_peak_or_valley = 1  # Valley
                        
                        cnt, wave = dp(idx + 1, digit, prev_digit, next_is_less, True)
                        
                        total_count += cnt
                        # Every complete valid number formed downstream will include the peak/valley status of the current triplet
                        total_wave += wave + (is_peak_or_valley * cnt)
                
                memo[state] = (total_count, total_wave)
                return memo[state]
            
            return dp(0, -1, -1, False, False)[1]

        return countWaviness(num2) - countWaviness(num1 - 1)
