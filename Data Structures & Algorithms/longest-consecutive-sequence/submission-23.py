class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNums = set(nums)
        res = 0
        for n in nums:
            if n-1 not in setNums:
                cnt = 1
                while n+cnt in setNums:
                    cnt+=1
                res = max(res, cnt)
        return res