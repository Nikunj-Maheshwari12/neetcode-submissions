class Solution:
    def largestRectangleArea(self, heights):
        stack = []
        max_area = 0

        for i in range(len(heights) + 1):
            current_height = 0 if i == len(heights) else heights[i]

            while stack and heights[stack[-1]] > current_height:
                height = heights[stack.pop()]

                if not stack:
                    width = i
                else:
                    width = i - stack[-1] - 1

                area = height * width
                max_area = max(max_area, area)

            if i < len(heights):
                stack.append(i)

        return max_area