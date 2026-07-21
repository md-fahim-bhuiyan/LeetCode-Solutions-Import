from typing import List

class Solution:
    def maxLength(self, arr: List[str]) -> int:
        def dfs(index, used):
            ans = len(used)

            for i in range(index, len(arr)):
                s = arr[i]

                # Skip strings with duplicate characters
                if len(set(s)) != len(s):
                    continue

                # Check for overlap
                if any(c in used for c in s):
                    continue

                for c in s:
                    used.add(c)

                ans = max(ans, dfs(i + 1, used))

                for c in s:
                    used.remove(c)

            return ans

        return dfs(0, set())