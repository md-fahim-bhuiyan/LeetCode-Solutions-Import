from typing import List

class Solution:
    def assignUmbrella(self, rain: List[int]) -> List[str]:
        n = len(rain)
        a = b = 0
        ans = []
        for i in range(n):
            bob = rain[i] == 1
            alice = i < n - 1 and rain[i] == 1 and rain[i + 1] == 1
            if alice and bob:
                if a <= b:
                    a += 1
                    ans.append("Alice")
                else:
                    b += 1
                    ans.append("Bob")
            elif bob:
                b += 1
                ans.append("Bob")
            else:
                ans.append("None")
        return ans