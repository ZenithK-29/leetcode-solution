class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        l = 0
        maxProfit = float("-inf")

        for r in range(1, len(prices)):

            if prices[l] > prices[r]:
                l = r
                continue
            
            else:

                profit = prices[r] - prices[l]
                maxProfit = max(maxProfit, profit)
        
        return 0 if maxProfit < 0 else maxProfit