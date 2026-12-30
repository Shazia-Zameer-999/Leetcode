class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        new_nums=sorted(nums)
        dict_new={}
        for i in new_nums:
            if i not in dict_new:
                dict_new[i]=1
            else:
                dict_new[i]+=1
        print(dict_new)
        output=[]
        for j in range(k):
            print("j=",j)
            new_dict=dict_new.copy()    
            maximum=max(dict_new.values())
            print("maximum=",maximum)
            for key,value in new_dict.items():
                if value==maximum:
                    print("key=",key)
                    output.append(key)
                    dict_new.pop(key)
                    break
        return output
        