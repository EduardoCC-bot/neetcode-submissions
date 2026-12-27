class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        min_val = prices[0]
        for i in range(1, len(prices)):
            res = max(res, prices[i] - min_val)
            min_val = min(prices[i], min_val)
        return res
