class Solution:
    def solveEquation(self, equation: str) -> str:
        def parse(expr):
            coef = 0
            const = 0
            i = 0
            n = len(expr)
            sign = 1
            while i < n:
                if expr[i] == '+':
                    sign = 1
                    i += 1
                elif expr[i] == '-':
                    sign = -1
                    i += 1
                j = i
                while j < n and (expr[j].isdigit()):
                    j += 1
                if j < n and expr[j] == 'x':
                    if i == j:
                        coef += sign
                    else:
                        coef += sign * int(expr[i:j])
                    i = j + 1
                else:
                    if i != j:
                        const += sign * int(expr[i:j])
                    i = j
            return coef, const
        
        left, right = equation.split('=')
        left_coef, left_const = parse(left)
        right_coef, right_const = parse(right)
        
        coef = left_coef - right_coef
        const = right_const - left_const
        
        if coef == 0:
            if const == 0:
                return "Infinite solutions"
            else:
                return "No solution"
        x = const // coef
        return f"x={x}"
