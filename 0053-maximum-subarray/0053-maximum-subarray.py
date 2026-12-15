class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        if len(nums)==1:
            return nums[0]
        
        max_sum=0
        current_sum=0
        for i in range(len(nums)):
            current_sum+=nums[i]
            if max_sum<current_sum:
                    max_sum=current_sum
            if current_sum<0:
                current_sum=0    
        if  max_sum==0 and len(nums)!=0:
            max_sum=max(nums)
        return max_sum

        
        