import collections
class Solution(object):
    def numKLenSubstrNoRepeats(self, S, K):
        if K > len(S):
            return 0
        
        freq = collections.defaultdict(int)
        count_of_good_lenK_windows = 0
        left, right = 0, 0

        while right < len(S):
            freq[S[right]] += 1
            
			###########################
	        # Highlevel Step 1
			###########################
            while freq[S[right]] == 2:
                freq[S[left]] -= 1
                left += 1
				
			###########################
            # Highlevel Step 2
			###########################
            if right - left + 1 == K:
                count_of_good_lenK_windows += 1
                freq[S[left]] -= 1
                left += 1

            right += 1

        return count_of_good_lenK_windows 