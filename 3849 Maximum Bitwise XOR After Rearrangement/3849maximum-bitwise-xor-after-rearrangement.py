class Solution:
    def maximumXor(self, s: str, t: str) -> str:
        # Count the available 0s and 1s in string t
        ones_t = t.count('1')
        zeros_t = len(t) - ones_t # Faster than counting '0' separately
        
        result = []
        
        # Greedily build the maximum XOR string from left to right
        for char in s:
            if char == '1':
                if zeros_t > 0:
                    result.append('1')
                    zeros_t -= 1
                else:
                    result.append('0')
                    ones_t -= 1
            else: # char == '0'
                if ones_t > 0:
                    result.append('1')
                    ones_t -= 1
                else:
                    result.append('0')
                    zeros_t -= 1
                    
        return "".join(result)