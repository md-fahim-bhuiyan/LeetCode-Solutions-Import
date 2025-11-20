class Solution:
    def generateTag(self,s):
        w=s.split()
        if not w: return '#'
        t='#'+w[0].lower()+''.join(x.capitalize() for x in w[1:])
        return t[:100]