class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        res = [0] * len(nums) 
        ceros = 0
        for n in nums:
            if n != 0:
                total *= n
            else:
                ceros += 1
        
        if ceros >= 2:
            return res

        for i in range(len(nums)):
            if nums[i] == 0:
                res[i] = total
            else:
                res[i] = int(total / nums[i]) if ceros < 1 else 0
        
        return res
                

                