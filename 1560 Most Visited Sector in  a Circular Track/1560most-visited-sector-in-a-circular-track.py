class Solution(object):
    def mostVisited(self, n, a):
        if a[0]<=a[-1]:
            return list(range(a[0],a[-1]+1))
        else:
            return list(range(1,a[-1]+1))+list(range(a[0],n+1))
        res = [0]*(n+1)
        for i in range(1,len(a)):
            if a[i-1]<a[i]:
                for j in range(a[i-1],a[i]+1):
                    res[j]+=1
            else:
                for j in range(a[i-1],n+1):
                    res[j]+=1
                for j in range(1,a[i]+1):
                    res[j]+=1
        m = max(res)
        ans = [x for x in range(1,n+1) if res[x]==m]
        return ans