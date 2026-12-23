class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        index_ceros = -1
        res = [0] * len(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                if index_ceros != -1:
                    return res
                else:
                    index_ceros = i
            else: 
                total *= nums[i]
        
        if index_ceros != -1:
            res[index_ceros] = total
            return res
        
        for i in range(len(nums)):
            res[i] = total//nums[i]
        return res
            

        
        

        