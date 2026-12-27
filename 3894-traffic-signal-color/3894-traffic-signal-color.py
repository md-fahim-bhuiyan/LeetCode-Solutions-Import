class Solution:
    def trafficSignal(self, t: int) -> str:
        return (lambda x: "Green" if x==0 else "Orange" if x==30 else "Red" if 30<x<=90 else "Invalid")(t)