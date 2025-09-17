from typing import List

class Solution:
    def getWordsInLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        n=len(words)
        def ham(a,b):
            if len(a)!=len(b): return -1
            d=0
            for x,y in zip(a,b):
                if x!=y:
                    d+=1
                    if d>1: return d
            return d
        dp=[1]*n
        par=[-1]*n
        bl,bi=1,0
        for i in range(n):
            for j in range(i):
                if groups[i]!=groups[j] and ham(words[i],words[j])==1 and dp[j]+1>dp[i]:
                    dp[i]=dp[j]+1
                    par[i]=j
            if dp[i]>bl: bl,bi=dp[i],i
        seq=[]
        while bi!=-1:
            seq.append(words[bi])
            bi=par[bi]
        return seq[::-1]
