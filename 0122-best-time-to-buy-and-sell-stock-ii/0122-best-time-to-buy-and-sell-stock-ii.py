class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cache = {}

        def helper(i, k):

            if i == len(prices):
                return 0

            if k == 0:
                return 0
            
            if (i, k) in cache:
                return cache[(i, k)]

            if k == 2: #buy
                buy = helper(i+1, k-1) - prices[i]
                not_buy = helper(i+1, k)

                cache[(i, k)] = max(buy, not_buy)
                return cache[(i, k)]
        

            if k == 1: #sell
                sell = helper(i+1, 2) + prices[i]
                not_sell = helper(i+1, k)

                cache[(i, k)] = max(sell, not_sell)
                return cache[(i, k)]

        return helper(0, 2)