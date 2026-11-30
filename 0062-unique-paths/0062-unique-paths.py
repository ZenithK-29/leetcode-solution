class Solution:
    def uniquePaths(self, m: int, n: int) -> int:


        dp = [[0] * (n+1) for _ in range(m+1)]

        dp[m-1][n-1] = 1

        for i in range(m-1, -1, -1):

            for j in range(n-1, -1, -1):

                dp[i][j] += dp[i+1][j] 
                dp[i][j] += dp[i][j+1]

        return dp[0][0]

        # cache = {}
        
        # def dfs(r, c):

        #     if r == m-1 and c == n-1:
        #         return 1
            
        #     if (r, c) in cache:
        #         return cache[(r, c)]
            
        #     if r < 0 or r >= m or c < 0 or c >= n:
        #         cache[(r, c)] = 0
        #         return 0
            
        #     down = dfs(r+1, c)
        #     right = dfs(r, c+1)

        #     cache[(r, c)] = down + right

        #     return cache[(r, c)]

        # return dfs(0, 0) 