class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        [1,2,4,6]

        """
        n = len(nums)
        right = [1] * n
        left = [1] * n
        
        left[0] = nums[0]
        right[-1] = nums[-1]

        for i in range(1, n): # [1,2,4,6]
            left[i] = left[i-1] * nums[i] # [1,2,8,48]
        
        for i in range(n-2, -1, -1):
            right[i] = right[i+1] * nums[i] # [,48,24,6]

        res = [0] * n
        # LEFT  [1,2,8,48]
        # RIGHT [48,48,24,6]
        # [48, 24, 12, 8]
        res [0] = right[1]
        res [-1] = left[-2]
        for i in range(1, n-1):
            res[i] = left[i-1] * right[i+1]
        return res
