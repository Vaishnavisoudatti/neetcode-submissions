class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        max_profit = 0
        min_price =prices[0]
        for i in range(n):
            if prices[i] < min_price:
                min_price = prices[i]
            prof = prices[i]-min_price
            max_profit= max(prof,max_profit)
        return max_profit
        