class Solution:
    def countBinaryPalindromes(self, n: int) -> int:
        if n==0:return 1
        s=bin(n)[2:]
        L,r=len(s),1
        for l in range(1,L):
            if l==1: r+=1
            else:    r+=1<<(((l+1)//2)-1)

        h=(L+1)//2
        p,lo=int(s[:h],2),1<<(h-1)
        if p>lo:
            r+=p-lo

        t=s[:h]+(s[:h][:-1][::-1] if L&1 else s[:h][::-1])
        if t<=s:
            r+=1
        return r