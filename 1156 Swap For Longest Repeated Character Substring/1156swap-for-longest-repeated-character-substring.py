class Solution:
    def maxRepOpt1(self, text: str) -> int:
        from collections import Counter
        n = len(text)
        count = Counter(text)
        max_len = 0
        
        # Group consecutive characters
        groups = []
        i = 0
        while i < n:
            char = text[i]
            j = i
            while j < n and text[j] == char:
                j += 1
            groups.append((char, j-i))
            i = j
        
        for idx, (char, length) in enumerate(groups):
            # Max length for current group using swap if more chars exist
            total = length
            if count[char] > length:
                total += 1
            max_len = max(max_len, total)
            
            # Check for pattern char...char separated by 1 different char
            if idx > 0 and idx < len(groups)-1:
                if groups[idx-1][0] == groups[idx+1][0] and groups[idx][1] == 1:
                    combined_len = groups[idx-1][1] + groups[idx+1][1]
                    if count[groups[idx-1][0]] > combined_len:
                        combined_len += 1
                    max_len = max(max_len, combined_len)
        
        return max_len
