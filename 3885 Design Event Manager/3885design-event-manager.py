import heapq

class EventManager:

    def __init__(self, events: list[list[int]]):
        self.active_priorities = {}
        self.pq = []
        
        for event_id, priority in events:
            self.active_priorities[event_id] = priority
            heapq.heappush(self.pq, (-priority, event_id))

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        self.active_priorities[eventId] = newPriority
        heapq.heappush(self.pq, (-newPriority, eventId))

    def pollHighest(self) -> int:
        while self.pq:
            neg_prio, event_id = heapq.heappop(self.pq)
            current_prio = -neg_prio
            if event_id in self.active_priorities and self.active_priorities[event_id] == current_prio:
                del self.active_priorities[event_id]
                return event_id
        return -1