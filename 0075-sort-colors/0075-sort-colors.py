class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        start, mid, end = 0, 0 , len(nums) - 1

        while mid <= end:

            if nums[mid] == 2:
                nums[mid], nums[end] = nums[end], nums[mid]
                # mid +=1
                end -=1
            
            elif nums[mid] == 0:
                nums[mid], nums[start] = nums[start], nums[mid]
                mid +=1
                start +=1
            
            else:
                mid +=1
        