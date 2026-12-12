class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = [[0] * (n+1) for _ in range(m+1)]

        for i in range(n+1):
            dp[m][i] = float("inf")

        for i in range(m+1):
            dp[i][n] = float("inf")
        
        dp[m-1][n-1] = grid[m-1][n-1]

        for i in range(m-1, -1, -1):

            for j in range(n-1, -1, -1):

                if i == m-1 and j == n-1:
                    continue
                
                else:

                    dp[i][j] = min(grid[i][j] + dp[i+1][j], grid[i][j] + dp[i][j+1])

        return dp[0][0]



        # cache = {}

        # def helper(i ,j):

        #     if i == m or j == n:
        #         return float("inf")

        #     if i == m -1 and j == n-1:
        #         return grid[i][j]

        #     if (i, j) in cache:
        #         return cache[(i, j)]

        #     down  = helper(i+1, j) + grid[i][j]
        #     right = helper(i, j+1) + grid[i][j]

        #     cache[(i, j)] = min(down, right)

        #     return cache[(i, j)]

        
        # return helper(0, 0)