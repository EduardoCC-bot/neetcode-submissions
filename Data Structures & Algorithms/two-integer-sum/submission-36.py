class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapa = {}

        for i in range(len(nums)):
            dif = target - nums[i]
            if dif in mapa:
                return [mapa[dif], i]
            mapa[nums[i]] = i