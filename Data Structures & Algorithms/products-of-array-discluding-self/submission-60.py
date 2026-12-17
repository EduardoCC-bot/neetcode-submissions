class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        right = [1] * n
        left = [1] * n
        
        left[0] = nums[0]
        right[-1] = nums[-1]

        for i in range(1, n): 
            left[i] = left[i-1] * nums[i] 
        
        for i in range(n-2, -1, -1):
            right[i] = right[i+1] * nums[i] 

        res = [0] * n
        res [0] = right[1]
        res [-1] = left[-2]
        
        for i in range(1, n-1):
            res[i] = left[i-1] * right[i+1]
        return res
