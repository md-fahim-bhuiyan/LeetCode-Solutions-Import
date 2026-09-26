from typing import List

class Solution:
    def evaluate(self, s: str, knowledge: List[List[str]]) -> str:
        mapping = {f"({k})": v for k, v in knowledge}
        
        sb = []
        i = 0
        n = len(s)
        
        while i < n:
            c = s[i]
            if c == '(':
                j = s.indexOf(')', i) if hasattr(s, 'indexOf') else s.find(')', i)
                key = s[i:j+1]
                sb.append(mapping.get(key, "?"))
                i = j
            else:
                sb.append(c)
            i += 1
            
        return "".join(sb)