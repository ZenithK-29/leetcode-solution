class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:

        n = len(prices)
        dp = [[0] * ((k*2)+1) for _ in range(n+1)]

        for i in range(n-1, -1, -1):

            for j in range(1, (k*2)+1):

                if j%2==0: # buy

                    dp[i][j] = max(dp[i+1][j-1] - prices[i], dp[i+1][j])

                elif j%2!=0: # sell

                    dp[i][j] = max(dp[i+1][j-1] + prices[i], dp[i+1][j])

        return dp[0][k*2]

        # def helper(i, k):

        #     cache = {}

        #     if i == len(prices):
        #         return 0

        #     if k == 0:
        #         return 0

        #     if (i, k) in cache:
        #         return cache[(i, k)]
            
        #     if k % 2 == 0: #buy

        #         buy = helper(i+1, k-1) - prices[i]
        #         not_buy = helper(i+1, k)
        #         cache[(i, k)] = max(buy, not_buy)
        #         return cache[(i, k)]

        #     if k % 2 != 0 : #sell

        #         sell = helper(i+1, k-1) + prices[i]
        #         not_sell = helper(i+1, k)
        #         cache[(i, k)] = max(sell, not_sell)
        #         return cache[(i, k)]

        # return helper(0, k*2)   