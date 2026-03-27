class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        def bits(x):
            r=[]
            while x:
                l=x& -x
                r.append(l.bit_length()-1)
                x-=l
            return r

        a=sorted(nums,reverse=True)
        n=len(a)
        if n<2: return 0

        S=[0]*31
        B=[None]*n
        for i,v in enumerate(a):
            b=bits(v); B[i]=b
            for t in b: S[t] |= (1<<i)

        am=(1<<n)-1
        m=0; tt=a[0]
        for i,v in enumerate(a):
            if v*tt<=m: break
            conf=0
            for t in B[i]: conf |= S[t]
            allow=am^conf
            if allow:
                j=(allow & -allow).bit_length()-1
                p=v*a[j]
                if p>m: m=p

        return m