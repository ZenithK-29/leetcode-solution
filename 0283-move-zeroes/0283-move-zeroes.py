class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        l = 0

        for l in range(0, len(nums)):
            if nums[l] == 0:
                break
        
        for r in range(l+1, len(nums)):

            if nums[r] != 0:
                nums[l], nums[r] = nums[r], nums[l]
                l +=1
        




        