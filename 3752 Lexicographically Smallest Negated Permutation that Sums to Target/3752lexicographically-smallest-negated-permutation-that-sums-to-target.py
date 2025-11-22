class Solution:
    def lexSmallestNegatedPerm(self, n: int, target: int):
        S = n * (n + 1) // 2
        
        diff = S - target
        
        if diff < 0 or diff % 2 != 0:
            return []
            
        T_neg = diff // 2

        N = set()
        R = set()

        for i in range(n, 0, -1):
            if T_neg >= i:
                N.add(i)
                T_neg -= i
            else:
                R.add(i)
        
        if T_neg != 0:
            return [] 

        V = []
        for x in N:
            V.append(-x)
        for x in R:
            V.append(x)
            
        V.sort()
        
        return V