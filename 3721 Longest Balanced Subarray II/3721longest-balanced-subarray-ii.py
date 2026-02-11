from typing import List
import sys
sys.setrecursionlimit(2*10**5)

class N:
    def __init__(self):
        self.mn=float('inf')
        self.mx=float('-inf')
        self.lz=0
def bs(a, t):
    l, r = 0, len(a) - 1
    while l <= r:
        m = (l + r) // 2
        if a[m] < t: l = m + 1
        elif a[m] > t: r = m - 1
        else: return m
    return -1

class SegT:
    def __init__(self,a):
        self.n=len(a); self.sz=1
        while self.sz<self.n:self.sz*=2
        self.mn=[float('inf')]*(2*self.sz)
        self.mx=[float('-inf')]*(2*self.sz)
        self.lz=[0]*(2*self.sz)
        for i,v in enumerate(a):
            self.mn[self.sz+i]=v; self.mx[self.sz+i]=v
        for i in range(self.sz-1,0,-1):
            self.mn[i]=min(self.mn[2*i],self.mn[2*i+1])
            self.mx[i]=max(self.mx[2*i],self.mx[2*i+1])
    def _ap(self,i,v):
        self.mn[i]+=v; self.mx[i]+=v; self.lz[i]+=v
    def _pd(self,i):
        if self.lz[i]:
            v=self.lz[i]
            self._ap(2*i,v); self._ap(2*i+1,v)
            self.lz[i]=0
    def add(self,l,r,v,i=1,il=0,ir=None):
        if ir is None: ir=self.sz
        if r<=il or ir<=l:return
        if l<=il and ir<=r:
            self._ap(i,v); return
        self._pd(i); m=(il+ir)//2
        self.add(l,r,v,2*i,il,m); self.add(l,r,v,2*i+1,m,ir)
        self.mn[i]=min(self.mn[2*i],self.mn[2*i+1])
        self.mx[i]=max(self.mx[2*i],self.mx[2*i+1])
    def first(self,l,r,t,i=1,il=0,ir=None):
        if ir is None: ir=self.sz
        if r<=il or ir<=l or t<self.mn[i] or t>self.mx[i]: return -1
        if ir-il==1: return il if il<self.n and self.mn[i]==t else -1
        self._pd(i); m=(il+ir)//2
        x=self.first(l,r,t,2*i,il,m)
        return x if x!=-1 else self.first(l,r,t,2*i+1,m,ir)
        	
class Fenw:
    def __init__(self,n):
        self.n=n; self.f=[0]*(n+1)
    def upd(self,i,d):
        i+=1
        while i<=self.n:
            self.f[i]+=d; i+=i&-i
    def pref(self,i):
        s=0; i+=1
        while i:
            s+=self.f[i]; i-=i&-i
        return s
    def kth(self,k):
        idx=0; bit=1<<(self.n.bit_length()-1)
        while bit:
            t=idx+bit
            if t<=self.n and self.f[t]<k:
                idx=t; k-=self.f[t]
            bit>>=1
        return idx
        
class DSU:
    __slots__ = ('p','c')
    def __init__(self,n):
        self.p = [-1]*n
        self.c = n
    def find(self,x):
        p = self.p
        while p[x] >= 0:
            if p[p[x]] >= 0:
                p[x] = p[p[x]]
            x = p[x]
        return x
    def unite(self,a,b):
        p = self.p
        a = self.find(a); b = self.find(b)
        if a == b: return False
        if p[a] > p[b]: a, b = b, a
        p[a] += p[b]; p[b] = a
        self.c -= 1
        return True

class Solution:
    def longestBalanced(self, a: List[int]) -> int:
        n=len(a)
        if n==0:return 0
        x=[1 if v%2==0 else -1 for v in a]
        pr=[-1]*n; last={}
        for i,v in enumerate(a):
            if v in last: pr[i]=last[v]
            last[v]=i
        px=[0]*(n+1)
        for i in range(n): px[i+1]=px[i]+x[i]
        st=SegT(px)
        ans=0
        for j in range(n):
            p=pr[j]
            if p!=-1: st.add(0,p+1,x[j])
            i=st.first(0,j+1,px[j+1])
            if i!=-1: ans=max(ans,j-i+1)
        return ans