class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:
        t = tuple(target)
        seen = set(map(tuple, points))
        if t in seen:
            return 0
        k = 0
        while True:
            k += 1
            pts = list(seen)
            nxt = set()
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    nxt.add(((pts[i][0]+pts[j][0])//2, (pts[i][1]+pts[j][1])//2, (pts[i][2]+pts[j][2])//2))
            if t in nxt:
                return k
            if nxt <= seen:
                return -1
            seen |= nxt