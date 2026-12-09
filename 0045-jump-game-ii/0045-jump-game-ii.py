class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps =0
        cur_end = 0
        furthest =0 
        for i in range(len(nums)-1):
            furthest = max(furthest, i+ nums[i])

            if i == cur_end:
                jumps+=1
                cur_end = furthest
        return jumps
        