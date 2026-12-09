class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        left=0
        right=n-1
        maxarea=float('-inf')
        h=float('inf')
        while left<right:
            width=right-left
            h=min(height[left],height[right])
            area=width*h
            maxarea=max(area,maxarea)
            if height[left] < height[right]:
                left+=1
            else:
                right-=1
        return maxarea

            

        