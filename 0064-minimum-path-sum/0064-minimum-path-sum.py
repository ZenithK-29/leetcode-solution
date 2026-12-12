class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        cache = {}

        def helper(i ,j):

            if i == m or j == n:
                return float("inf")

            if i == m -1 and j == n-1:
                return grid[i][j]

            if (i, j) in cache:
                return cache[(i, j)]

            down  = helper(i+1, j) + grid[i][j]
            right = helper(i, j+1) + grid[i][j]

            cache[(i, j)] = min(down, right)

            return cache[(i, j)]

        
        return helper(0, 0)