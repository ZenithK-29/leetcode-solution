class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        
        res = [1] * len(nums)
        maxLis = 1

        for i in range(len(nums)):

            for j in range(i):

                if nums[i] > nums[j]:
                    res[i] = max(res[i], res[j] + 1)
            if maxLis < res[i]:
                maxLis = res[i]
        
        return maxLis