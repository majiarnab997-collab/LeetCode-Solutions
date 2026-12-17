class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_number={}
        for i in range(len(nums)-1,-1,-1):
            sample_sub=target-nums[i]
            if sample_sub in dict_number:
                return [i,dict_number[sample_sub]]
            dict_number[nums[i]]=i
        

        