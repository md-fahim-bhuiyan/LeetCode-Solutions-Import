class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        max_area = 0
        cols = len(matrix[0])
        heights = [0] * (cols + 1)  # Extra 0 at end to flush stack easily

        for row in matrix:
            for i in range(cols):
                # Increase height if '1', reset to 0 if '0'
                heights[i] = heights[i] + 1 if row[i] == '1' else 0

            stack = []
            for i in range(cols + 1):
                while stack and heights[i] < heights[stack[-1]]:
                    h = heights[stack.pop()]
                    # width depends on previous smaller height index
                    w = i if not stack else i - stack[-1] - 1
                    max_area = max(max_area, h * w)
                stack.append(i)

        return max_area
