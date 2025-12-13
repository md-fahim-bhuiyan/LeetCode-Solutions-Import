import re
from typing import List

class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        order = ["electronics", "grocery", "pharmacy", "restaurant"]
        buckets = {b: [] for b in order}
        pattern = re.compile(r'^[A-Za-z0-9_]+$')

        for c, b, active in zip(code, businessLine, isActive):
            if not active:
                continue
            if not c or not pattern.match(c):
                continue
            if b not in buckets:
                continue
            buckets[b].append(c)

        result = []
        for b in order:
            result.extend(sorted(buckets[b]))

        return result
