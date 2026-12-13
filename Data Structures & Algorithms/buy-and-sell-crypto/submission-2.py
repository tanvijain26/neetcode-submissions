class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit=0
        buyp=prices[0]
        for i in range(1,len(prices)):
            sellp=prices[i]
            diff=sellp-buyp

            profit=max(profit,diff)
            buyp=min(buyp,prices[i])
        return profit