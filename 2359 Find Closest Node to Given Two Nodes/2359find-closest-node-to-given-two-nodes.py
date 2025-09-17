class Solution:
    def closestMeetingNode(self, edges: List[int], node1: int, node2: int) -> int:
        def get_dist(start):
            dist = [-1] * len(edges)
            d, cur = 0, start
            while cur != -1 and dist[cur] == -1:
                dist[cur] = d
                d += 1
                cur = edges[cur]
            return dist
        
        dist1, dist2 = get_dist(node1), get_dist(node2)
        ans, best = -1, float("inf")

        for i in range(len(edges)):
            if dist1[i] != -1 and dist2[i] != -1:
                if max(dist1[i], dist2[i]) < best:
                    best = max(dist1[i], dist2[i])
                    ans = i
        return ans
