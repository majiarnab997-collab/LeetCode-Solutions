class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        empty_list=[]
        for i in range(len(nums)):
            sub=target-nums[i]
            sample_list=nums[i+1:]
            if sub in sample_list:
                index_of_numbers=sample_list.index(sub)
                return [i,index_of_numbers+i+1]
        