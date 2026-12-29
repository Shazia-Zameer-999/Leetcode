class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        output=[]
        output_dict={}
        main=[]
        for str in strs:
            output.append("".join(sorted(str)))
        for index,word in enumerate(output):
            if word not in output_dict:
                output_dict[word]=[strs[index]]
            else:
                output_dict[word]+=[strs[index]]
            
        for values in output_dict.values():
            main.append(values)
        return main
        