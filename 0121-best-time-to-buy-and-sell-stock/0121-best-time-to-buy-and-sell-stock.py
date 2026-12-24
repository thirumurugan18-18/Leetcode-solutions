class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        p_min = prices[0]
        profit =0
        for i in range (len(prices)):
            max_profit = prices[i]-p_min
            if max_profit>profit:
                profit= max_profit
            p_min = min(p_min,prices[i])
        return profit        