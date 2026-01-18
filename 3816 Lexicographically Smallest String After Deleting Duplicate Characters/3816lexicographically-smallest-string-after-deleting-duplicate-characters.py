class Solution:
    def lexSmallestAfterDeletion(self, s: str) -> str:
        ft = [0] * 26
        for c in s:
            ft[ord(c) - 97] += 1
        
        sk = []
        curr = [0] * 26
        
        for c in s:
            k = ord(c) - 97
            ft[k] -= 1
            
            while sk and sk[-1] > c:
                top = ord(sk[-1]) - 97
                if curr[top] + ft[top] > 1:
                    curr[top] -= 1
                    sk.pop()
                else:
                    break
            
            sk.append(c)
            curr[k] += 1
            
        while sk:
            k = ord(sk[-1]) - 97
            if curr[k] > 1:
                curr[k] -= 1
                sk.pop()
            else:
                break
                
        return "".join(sk)