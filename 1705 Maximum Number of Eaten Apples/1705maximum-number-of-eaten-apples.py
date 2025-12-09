import heapq

class Solution:
    def eatenApples(self, apples, days):
        n = len(apples)
        h = []  # min-heap of (expire_day, count)
        day = 0
        eaten = 0
        
        while day < n or h:
            # If today still grows apples, add them
            if day < n and apples[day] > 0:
                expire = day + days[day]
                heapq.heappush(h, (expire, apples[day]))
            
            # Remove rotten or empty batches
            while h and (h[0][0] <= day or h[0][1] == 0):
                heapq.heappop(h)
            
            # Eat 1 apple from earliest expiring batch
            if h:
                expire, count = heapq.heappop(h)
                eaten += 1
                if count > 1:
                    heapq.heappush(h, (expire, count - 1))
            
            day += 1
        
        return eaten
