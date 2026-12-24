class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mini=prices[0]
        maxpro=0
        for i in prices:
            if(i<mini):
                mini=i
            pro=i-mini
            maxpro=max(pro,maxpro)
        return maxpro