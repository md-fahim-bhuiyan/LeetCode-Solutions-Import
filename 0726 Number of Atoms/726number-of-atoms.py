from collections import defaultdict

class Solution:
    def countOfAtoms(self, formula: str) -> str:
        import re
        stack = [defaultdict(int)]
        i, n = 0, len(formula)
        
        while i < n:
            if formula[i] == '(':
                stack.append(defaultdict(int))
                i += 1
            elif formula[i] == ')':
                i += 1
                j = i
                while j < n and formula[j].isdigit():
                    j += 1
                multiplier = int(formula[i:j] or 1)
                top = stack.pop()
                for key, val in top.items():
                    stack[-1][key] += val * multiplier
                i = j
            else:
                j = i + 1
                while j < n and formula[j].islower():
                    j += 1
                name = formula[i:j]
                i = j
                while j < n and formula[j].isdigit():
                    j += 1
                count = int(formula[i:j] or 1)
                stack[-1][name] += count
                i = j
        
        result = ''
        for atom in sorted(stack[-1]):
            cnt = stack[-1][atom]
            result += atom + (str(cnt) if cnt > 1 else '')
        return result
