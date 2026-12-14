class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        numbers_characture=[len(i) for i in strs]
        min_number_characture=min(numbers_characture)
        prefix_string=""
        for i in range(min_number_characture):
            sample_prefix_string=strs[0][i]
            for j in strs:
                if (sample_prefix_string!=j[i]):
                    return prefix_string
            prefix_string+=strs[0][i]
        return prefix_string
            
        
            

         

