class Solution:
 def minLights(self, lights: list[int]) -> int:
  n=len(lights)
  d=[0]*(n+1)
  for i,v in enumerate(lights):
   if v:
    d[max(0,i-v)]+=1
    d[min(n,i+v+1)]-=1
  c=0
  for i in range(n):
   c+=d[i]
   d[i]=c
  a=i=0
  while i<n:
   if d[i]: i+=1
   else:
    a+=1
    i+=3
  return a