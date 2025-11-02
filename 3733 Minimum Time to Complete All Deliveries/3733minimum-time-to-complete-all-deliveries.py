import sys, math, heapq, bisect, random, secrets, copy, threading, itertools
from random import randint, getrandbits
from functools import cache, lru_cache        # comment out for cses
from collections import deque, Counter, defaultdict
from bisect import bisect_right, bisect_left
from types import GeneratorType

input = sys.stdin.readline
MOD = 998244353
SALT = random.getrandbits(32)
    
ii = lambda: int(input())
inp = lambda: list(map(int, input().split()))
inp1 = lambda: list(map(lambda x:int(x)-1, input().split()))
INF = 1<<60

from types import GeneratorType
 
def bootstrap(f, stack=[]):
    def wrappedfunc(*args, **kwargs):
        if stack:
            return f(*args, **kwargs)
        else:
            to = f(*args, **kwargs)
            while True:
                if type(to) is GeneratorType:
                    stack.append(to)
                    to = next(to)
                else:
                    stack.pop()
                    if not stack:           
                        break
                    to = stack[-1].send(to)
            return to
    return wrappedfunc
 
 
def divisors(x):
    front, rear = [], []
    for d1 in range(1, int(x**(0.5))+1): 
        if x%d1 == 0:
            d2 = x//d1
            front.append(d1)
            if d1 != d2:
                rear.append(d2)
                
    return front + rear[::-1]
 
def myhash(a, b):
    return ((a+b)*(a+b+1))//2 + b    
 
def sieve(n):
    prime = [True]*(n+1)
    prime[0:2] = [False, False]
    
    for i in range(2, int(n**0.5) + 1):
        if prime[i] == False:
            continue
        for j in range(i*i, n+1, i):
            prime[j] = False
            
    return [i for i, x in enumerate(prime) if x]
    
 
def compute_spf(n):
    spf = list(range(n+1))
    
    for i in range(2, int(n**0.5) + 1):
        if spf[i] != i: 
            continue
        for j in range(i*i, n+1, i):
            spf[j] = i
            
            
    return spf
    
 
 
def factorize(x):
    factors = {}
    
    while x != 1:
        p = spf[x]
        factors[p] = factors.get(p, 0) + 1
        x//= p
            
    return factors
    
 
def lcm(a, b):
    return (a*b)//math.gcd(a,b)
    
 
# MOD = 10**9 + 7
MAX = 10**6 + 50  # adjust this according to the constraints of the problem..!!
def precompute_factorials(MAX, MOD):
    fact = [1]*(MAX+1)
    for i in range(2, MAX+1):
        fact[i] = (fact[i-1]*i) % MOD
    
    inv = [1]*(MAX+1)
    inv[MAX] = pow(fact[MAX], MOD-2, MOD)
    for i in range(MAX-1, 0, -1):
        inv[i] = (inv[i+1]*(i+1)) % MOD
 
    return fact, inv
 

def C(n, r):
    if r > n or r < 0:
        return 0
    return (fact[n] * inv[r] % MOD) * inv[n-r] % MOD
 
 
 
def P(n, r):
    if r > n or r < 0:
        return 0
    return (fact[n] * inv[n-r]) % MOD

class Solution(object):
    def minimumTime(self, d, r):
        d1, d2 = d
        r1, r2 = r
        l = 1
        h = 10**18
        def solve(T):
            s1 = T - T//r1
            s2 = T - T//r2
            union = T - T//(r1*r2//math.gcd(r1,r2))
            return s1 >= d1 and s2 >= d2 and union >= d1 + d2
        while l < h:
            m = (l + h) // 2
            if solve(m):
                h = m
            else:
                l = m + 1
        return l
