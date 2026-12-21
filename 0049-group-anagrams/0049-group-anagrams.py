from collections import Counter,defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # result_list=[]
        # merking_list=["not visited"]*len(strs)
        # # dict_strs={}
        # for i in range(len(strs)):
        #     if merking_list[i] == "visited":
        #         continue
        #     count_a=Counter(strs[i])
        #     group = [strs[i]]
        #     merking_list[i]="visited"
        #     for j in range(i+1,len(strs)):
        #         if count_a==Counter(strs[j]) and merking_list[j]=="not visited":
        #             group.append(strs[j])
        #             merking_list[j]="visited"
        #     result_list.append(group)   
        # return result_list


        # default_dict=defaultdict(list)
        # for i in strs:
        #     key=tuple(sorted(Counter(i).items()))
        #     default_dict[key].append(i)
        # return list(default_dict.values())


        default_dict=defaultdict(list)
        for i in strs:
            chara=[0]*26
            for j in i:
                chara[ord(j)-ord("a")]+=1 
            default_dict[tuple(chara)].append(i)
        return list(default_dict.values())
