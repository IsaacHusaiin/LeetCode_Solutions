class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        
        counts = {}

        for num in nums :
            counts[num] = counts.get(num,0) +1 

        for num , c in counts.items():
            if c > len(nums)/ 2:
                return num 