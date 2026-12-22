class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        # A string 'goal' is a rotation of 's' if and only if:
        # 1. They have the exact same length.
        # 2. 'goal' exists inside 's + s'.
        return len(s) == len(goal) and goal in (s + s)
