class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        left_max_hight = [0] * n
        right_max_hight = [0] * n

        for i in range(1, n):
            left_max_hight[i]= max(left_max_hight[i-1], height[i-1])
        for i in range (n-2, -1, -1 ):
            right_max_hight[i] = max(right_max_hight[i+1], height[i+1])

        total_water=0
        for i in range(n):
            water_at_i = min(left_max_hight[i], right_max_hight[i]) - height[i]
            if water_at_i > 0:
                total_water+=water_at_i
        return total_water
                
        
            
        