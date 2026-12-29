# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         #navie approach
#         n = len(prices)
#         max_profit = 0 
#         for i in range(n):
#             for j in range(i+1,n):
#                 profit = prices[j] - prices[i]
#                 max_profit = max(profit,max_profit)
#         return max_profit 


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #navie approach
        n = len(prices)
        max_profit = 0 
        min_price = prices[0]
        for i in range(n):
            if prices[i] < min_price:
                min_price= prices[i]
            elif prices[i]- min_price > max_profit:
                max_profit = prices[i]-min_price
        return max_profit

        