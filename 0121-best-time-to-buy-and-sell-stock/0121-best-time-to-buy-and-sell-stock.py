class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        #tabular soln:
        n = len(prices)
        m = 3
        dp = [[0] * (m) for _ in range(n+1)]

        for i in range(1, m):

            for j in range(n-1, -1, -1):

                if i == 2:

                    buy = dp[j+1][i-1] - prices[j]
                    not_buy = dp[j+1][i]

                    dp[j][i] = max(buy, not_buy)
                
                if i == 1:

                    sell = dp[j+1][i-1] + prices[j]
                    not_sell = dp[j+1][i]

                    dp[j][i] = max(sell, not_sell)
        
        return dp[0][2]


        #recursive soln
        # def helper(i, k) :

        #     if i == len(prices):
        #         return 0
        
        #     if k == 0:
        #         return 0

        #     if k == 2: # buy

        #         buy= helper(i+1, k-1) - prices[i]
        #         not_buy= helper(i+1, k) 

        #         return max(buy, not_buy)

        #     if k == 1: # sell

        #         sell = helper(i+1, k-1) + prices[i]
        #         not_sell = helper(i+1, k)

        #         return max(sell, not_sell)

        # return helper(0, 2)