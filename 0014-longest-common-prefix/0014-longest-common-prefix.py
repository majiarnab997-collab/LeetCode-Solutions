class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_number_characture=min(len(i) for i in strs)
        for i in range(min_number_characture):
            sample_prefix_string=strs[0][i]
            for j in strs:
                if (sample_prefix_string!=j[i]):
                    return strs[0][:i]
        return strs[0][:min_number_characture]
            
        
            

         

