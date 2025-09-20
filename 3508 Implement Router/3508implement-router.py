from collections import deque, defaultdict
import bisect

class Router:
    def __init__(self, memoryLimit: int):
        self.memoryLimit = memoryLimit
        self.queue = deque()
        self.packetSet = set()
        self.destMap = defaultdict(list)

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        packet = (source, destination, timestamp)
        if packet in self.packetSet:
            return False
        if len(self.queue) == self.memoryLimit:
            old_src, old_dst, old_ts = self.queue.popleft()
            self.packetSet.remove((old_src, old_dst, old_ts))
            idx = bisect.bisect_left(self.destMap[old_dst], old_ts)
            if idx < len(self.destMap[old_dst]) and self.destMap[old_dst][idx] == old_ts:
                self.destMap[old_dst].pop(idx)
        self.queue.append(packet)
        self.packetSet.add(packet)
        bisect.insort(self.destMap[destination], timestamp)
        return True

    def forwardPacket(self) -> list[int]:
        if not self.queue:
            return []
        src, dst, ts = self.queue.popleft()
        self.packetSet.remove((src, dst, ts))
        idx = bisect.bisect_left(self.destMap[dst], ts)
        if idx < len(self.destMap[dst]) and self.destMap[dst][idx] == ts:
            self.destMap[dst].pop(idx)
        return [src, dst, ts]

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        arr = self.destMap[destination]
        left = bisect.bisect_left(arr, startTime)
        right = bisect.bisect_right(arr, endTime)
        return right - left
