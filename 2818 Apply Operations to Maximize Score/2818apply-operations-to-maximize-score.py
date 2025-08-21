from typing import List
MOD=10**9+7

class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        N=100000
        spf=list(range(N+1))
        for i in range(2,int(N**0.5)+1):
            if spf[i]==i:
                for j in range(i*i,N+1,i):
                    if spf[j]==j: spf[j]=i
        def score(x):
            s=set()
            while x>1:
                s.add(spf[x]); x//=spf[x]
            return len(s)
        ps=[score(x) for x in nums]

        n=len(nums); L=[0]*n; R=[0]*n; st=[]
        for i in range(n):
            c=1
            while st and ps[st[-1][0]]<ps[i]: c+=st.pop()[1]
            L[i]=c; st.append((i,c))
        st=[]
        for i in range(n-1,-1,-1):
            c=1
            while st and ps[st[-1][0]]<=ps[i]: c+=st.pop()[1]
            R[i]=c; st.append((i,c))
        freq=[L[i]*R[i] for i in range(n)]

        def modpow(a,b):
            res=1
            while b:
                if b&1: res=res*a%MOD
                a=a*a%MOD; b//=2
            return res

        ans=1
        for i in sorted(range(n),key=lambda i:-nums[i]):
            use=min(k,freq[i])
            ans=ans*modpow(nums[i],use)%MOD
            k-=use
            if not k: break
        return ans
