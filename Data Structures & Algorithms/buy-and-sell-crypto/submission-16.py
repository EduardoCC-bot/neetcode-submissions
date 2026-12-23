class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0

        """
        min value: 1
        profit = sell - buy
        max(res, profit)
        if num in i < minval:
            minval = num in i

        """
        min_val = prices[0]
        for i in range(1, len(prices)):
            profit = prices[i] - min_val
            res = max(res, profit)
            if prices[i] < min_val:
                min_val = prices[i]
        return res
