class Solution:
    def mergeCharacters(self, s: str, k: int) -> str:
        stack = []
        window = set()
        for char in s:
            if char in window:
                continue
            stack.append(char)
            window.add(char)            
            if len(window) == k + 1:
                window.remove(stack[-k - 1])
        return ''.join(stack)