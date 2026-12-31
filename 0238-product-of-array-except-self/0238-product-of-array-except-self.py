class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        def multiply(nums_list):
            mult=1
            for num in nums_list:
                mult=mult*num
            return (mult)
        temp=multiply(nums)
        output=[]
        for i in nums:
            if i==0:
                new_nums=nums.copy()
                new_nums.remove(i)
                result=multiply(new_nums)
                output.append(round(result))
            else:
                result=temp/i
                output.append(round(result))

        return output
        