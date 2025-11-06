class Solution:
    def parseBoolExpr(self, expression: str) -> bool:
        stack = []
        for c in expression:
            if c == ')':
                vals = []
                while stack[-1] != '(':
                    vals.append(stack.pop())
                stack.pop()
                op = stack.pop()
                if op == '!':
                    stack.append('t' if vals[0] == 'f' else 'f')
                elif op == '&':
                    stack.append('t' if all(v == 't' for v in vals) else 'f')
                elif op == '|':
                    stack.append('t' if any(v == 't' for v in vals) else 'f')
            elif c != ',':
                stack.append(c)
        return stack[-1] == 't'
