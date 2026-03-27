class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        cnt = Counter(s)
        cnt2 = defaultdict(list)
        for k, v in cnt.items():
            cnt2[v].append(k)
        res = ""
        nv = -1
        for v, g in cnt2.items():
            t = "".join(g)
            if len(t) > len(res):
                nv = v
                res = t
            elif v > nv and len(t) == len(res):
                nv = v
                res = t
        return res