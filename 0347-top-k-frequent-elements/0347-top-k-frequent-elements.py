from collections import Counter,defaultdict
class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        frequant_of_all_element=Counter(nums)
        return [num for num, count in frequant_of_all_element.most_common(k)]






        