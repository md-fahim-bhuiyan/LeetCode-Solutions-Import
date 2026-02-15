import heapq
from functools import lru_cache
from typing import List
import sys
import collections


def bs(a, t):
    l, r = 0, len(a) - 1
    while l <= r:
        m = (l + r) // 2
        if a[m] < t: l = m + 1
        elif a[m] > t: r = m - 1
        else: return m
    return -1

class SegT:
    def __init__(self, a, d=10**18, f=min):
        self.n = len(a)
        self.sz = 1
        while self.sz < self.n: self.sz *= 2
        self.d, self.f = d, f
        self.t = [0] * (2 * self.sz)
        self.lz = [0] * (2 * self.sz)
        for i, v in enumerate(a): self.t[self.sz+i] = v
        for i in range(self.sz-1, 0, -1): self.t[i] = f(self.t[2*i], self.t[2*i+1])
    def push(self, i):
        if self.lz[i]:
            for c in (2*i, 2*i+1):
                self.t[c] += self.lz[i]
                self.lz[c] += self.lz[i]
            self.lz[i] = 0
    def upd(self, l, r, v, i=1, il=0, ir=None):
        if ir is None: ir = self.sz
        if r<=il or ir<=l: return
        if l<=il and ir<=r:
            self.t[i]+=v; self.lz[i]+=v; return
        self.push(i)
        m = (il+ir)//2
        self.upd(l, r, v, 2*i, il, m)
        self.upd(l, r, v, 2*i+1, m, ir)
        self.t[i] = self.f(self.t[2*i], self.t[2*i+1])
    def qry(self, p, i=1, il=0, ir=None):
        if ir is None: ir = self.sz
        if ir-il==1: return self.t[i]
        self.push(i)
        m = (il+ir)//2
        return self.qry(p, 2*i, il, m) if p< m else self.qry(p, 2*i+1, m, ir)
        	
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
    def maxXor(self, A: list[int], K: int) -> int:
        N = len(A)
        P = [0] * (N + 1)
        for i in range(N):
            P[i+1] = P[i] ^ A[i]
        
        T = [[-1, -1, -1]]
        
        def ins(v, idx):
            n = 0
            T[n][2] = idx
            for i in range(15, -1, -1):
                b = (v >> i) & 1
                if T[n][b] == -1:
                    T[n][b] = len(T)
                    T.append([-1, -1, -1])
                n = T[n][b]
                T[n][2] = idx

        def qry(v, lim):
            n, res = 0, 0
            for i in range(15, -1, -1):
                b = (v >> i) & 1
                d = 1 - b
                if T[n][d] != -1 and T[T[n][d]][2] >= lim:
                    res |= (1 << i)
                    n = T[n][d]
                else:
                    n = T[n][b]
            return res

        ans, l = 0, 0
        q1, q2 = collections.deque(), collections.deque()
        ins(0, 0)
        
        for r in range(N):
            while q1 and A[q1[-1]] <= A[r]: q1.pop()
            while q2 and A[q2[-1]] >= A[r]: q2.pop()
            q1.append(r)
            q2.append(r)
            
            while A[q1[0]] - A[q2[0]] > K:
                l += 1
                if q1[0] < l: q1.popleft()
                if q2[0] < l: q2.popleft()
            
            ans = max(ans, qry(P[r+1], l))
            ins(P[r+1], r+1)
            
        return ans