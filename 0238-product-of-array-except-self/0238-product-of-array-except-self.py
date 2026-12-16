class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result_list=[1 for i in range(len(nums))]
        prefix=1
        suffix=1
        for i in range(len(nums)):
            result_list[i]=prefix
            prefix*=nums[i]
        for j in range(len(nums)-1,-1,-1):
            result_list[j]*=suffix
            suffix*=nums[j]


        return result_list