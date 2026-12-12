class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        cache = {}

        def helper(i, j):

            if (i, j) in cache:
                return cache[(i, j)]

            if i == len(word1):
                cache[(i, j)] = len(word2) - j
                return cache[(i, j)]
            
            if j == len(word2):
                cache[(i, j)] = len(word1) - i
                return cache[(i, j)] 
            
            #if char are same the min cost is 0
            if word1[i] == word2[j]:
                cache[(i, j)] = helper(i+1, j+1)
                return cache[(i, j)]

            insert = helper(i, j+1) + 1 
            replace = helper(i+1, j+1) + 1
            delete = helper(i+1, j) + 1

            cache[((i, j))] = min(insert, replace, delete)

            return cache[((i, j))]

        return helper(0, 0)