MOD=10**9+7

class Solution:
    def totalBeauty(self, nums: List[int]) -> int:
        def add(i,x):
            while i<=n:
                if bit[i]==0: touched.append(i)
                bit[i]+=x
                if bit[i]>=MOD: bit[i]-=MOD
                i+=i&-i

        def sumq(i):
            s=0
            while i>0:
                s+=bit[i]
                if s>=MOD: s-=MOD
                i-=i&-i
            return s

        n=len(nums)
        mx=max(nums)
        pos=[[] for _ in range(mx+1)]
        for i,v in enumerate(nums,1):
            pos[v].append(i)
        phi=list(range(mx+1))
        for p in range(2,mx+1):
            if phi[p]==p:
                for k in range(p,mx+1,p):
                    phi[k]=phi[k]//p*(p-1)
        bit=[0]*(n+2)
        touched=[]

        res=0
        for d in range(1,mx+1):
            tot=0
            for m in range(d,mx+1,d):
                pl=pos[m]
                if not pl: continue
                tmp=[]
                for idx in pl:
                    s=sumq(idx-1)
                    v=s+1
                    if v>=MOD: v-=MOD
                    tmp.append((idx,v))
                    tot+=v
                    if tot>=MOD: tot-=MOD
                for idx,v in tmp:
                    add(idx,v)
            if tot:
                res=(res+phi[d]*tot)%MOD
            for p in touched: bit[p]=0
            touched.clear()
        return res%MOD