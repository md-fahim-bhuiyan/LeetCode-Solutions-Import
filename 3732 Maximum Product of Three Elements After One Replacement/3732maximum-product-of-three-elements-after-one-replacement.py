from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        M=10**5
        INF=10**18
        class K:
            __slots__=("h1","h2","h3","l1","l2","a1","a2")
            def __init__(self):
                self.h1=-INF; self.h2=-INF; self.h3=-INF
                self.l1=INF; self.l2=INF
                self.a1=0; self.a2=0
            def push(self,x):
                if x>=self.h1:
                    self.h3=self.h2; self.h2=self.h1; self.h1=x
                elif x>=self.h2:
                    self.h3=self.h2; self.h2=x
                elif x>=self.h3:
                    self.h3=x
                if x<=self.l1:
                    self.l2=self.l1; self.l1=x
                elif x<=self.l2:
                    self.l2=x
                y=x if x>=0 else -x
                if y>=self.a1:
                    self.a2=self.a1; self.a1=y
                elif y>=self.a2:
                    self.a2=y
        t=K()
        for x in nums:
            t.push(x)
        n=len(nums)
        if n==3:
            return M*t.a1*t.a2
        prod=lambda x,y,z:x*y*z
        base=max(prod(t.h1,t.h2,t.h3),prod(t.h1,t.l1,t.l2))
        extra=M*t.a1*t.a2
        return base if base>=extra else extra