class Solution:
    def passwordStrength(self, password: str) -> int:
        points = 0
        for c in set(password):
            if 'a' <= c <= 'z':
                points += 1
            elif 'A' <= c <= 'Z':
                points += 2
            elif '0' <= c <= '9':
                points += 3
            elif c in "!@#$%":
                points += 5
        return points