class Solution:
    def maxArea(self, height: list[int]) -> int:
        right = len(height) -1
        left = 0 
        max_area = 0
        while left < right : 
            width = right - left 
            max_height = min(height[left], height[right])
            area = max_height * width

            if height[left] < height[right]:
                left+=1
            else :
                right-=1 
            max_area = max(max_area, area)
        return max_area