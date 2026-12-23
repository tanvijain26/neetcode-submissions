class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack=[]
        maxarea=0
        heights.append(0)
        for i in range(len(heights)):
            while stack and heights[i]<heights[stack[-1]]:
                height=heights[stack.pop()]
                width=i if not stack else i-stack[-1]-1
                area=height*width
                maxarea=max(area,maxarea)
            stack.append(i)
        return maxarea
