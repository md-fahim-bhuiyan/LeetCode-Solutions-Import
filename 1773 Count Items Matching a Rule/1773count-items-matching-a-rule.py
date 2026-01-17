class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        index = 0 if ruleKey == "type" else 1 if ruleKey == "color" else 2
        
        return sum(1 for item in items if item[index] == ruleValue)