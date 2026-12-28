class Solution:
    def trap(self, height: list[int]) -> int:

        n = len(height)
        
        #leftMax:
        leftMax = [0] * len(height)
        leftMax[0] = height[0]

        for i in range(1, len(height)):
            leftMax[i] = max(leftMax[i-1], height[i])
        
        #rightMax
        rightMax = [0] * len(height)
        rightMax[n-1] = height[n-1]

        for i in range(n-2, -1, -1):
            rightMax[i] =  max(rightMax[i+1], height[i])
        
        #calc total water
        total_water = 0

        for i in range(len(height)):

            if height[i] < leftMax[i] and height[i] < rightMax[i]:
                total_water += (min(leftMax[i], rightMax[i]) - height[i])

        return total_water