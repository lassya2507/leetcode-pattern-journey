class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        prof = 0 
        min_prices = prices[0]
        for i in range(len(prices)):
            min_prices = min(min_prices, prices[i])
            prof = max(prof,prices[i]-min_prices)
        return prof

