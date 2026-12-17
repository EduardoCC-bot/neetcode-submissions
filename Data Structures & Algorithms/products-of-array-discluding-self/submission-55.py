class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        indx_cero = -1
        for i, n in enumerate(nums):
            if n != 0:
                total *= n
            elif indx_cero != -1:
                return [0] * len(nums)
            else:
                indx_cero = i

        if indx_cero != -1:
            res = [0] * len(nums)
            res[indx_cero] = total 
            return res

        return [total // n for n in nums]
                

                