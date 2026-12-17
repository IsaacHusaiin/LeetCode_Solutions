class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        right = 0
        cur_sum =0
        left =0
        best = float('inf')
        

        for right in range(len(nums)):
            cur_sum += nums[right]
            while cur_sum >= target: 
                best = min(best, right-left +1 )
                cur_sum -=nums[left]
                left+=1
        if best == float('inf'):
            return 0
        return best

