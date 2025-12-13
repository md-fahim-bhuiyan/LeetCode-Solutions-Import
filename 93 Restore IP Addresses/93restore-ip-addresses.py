from typing import List

class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        result = []

        def backtrack(start: int, parts: List[str]):
            if len(parts) == 4:
                if start == len(s):
                    result.append(".".join(parts))
                return
            if len(parts) > 4:
                return
            
            for length in range(1, 4):
                if start + length > len(s):
                    break
                
                segment = s[start:start+length]
                if (segment.startswith('0') and len(segment) > 1) or int(segment) > 255:
                    continue
                
                backtrack(start + length, parts + [segment])
        
        backtrack(0, [])
        return result
