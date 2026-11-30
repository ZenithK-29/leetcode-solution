class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        cache = {}
        
        def dfs(r, c):

            if r == m-1 and c == n-1:
                return 1
            
            if (r, c) in cache:
                return cache[(r, c)]
            
            if r < 0 or r >= m or c < 0 or c >= n:
                cache[(r, c)] = 0
                return 0
            
            down = dfs(r+1, c)
            right = dfs(r, c+1)

            cache[(r, c)] = down + right

            return cache[(r, c)]

        return dfs(0, 0) 