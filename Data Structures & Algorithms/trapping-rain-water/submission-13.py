class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = [0] * len(height)
        right_max = [0] * len(height)
        
        for i in range(1, len(height)):
            left_max[i] = max(left_max[i - 1], height[i - 1])
        for k in range(len(height)-2, -1 , -1):
            right_max[k] = max(right_max[k + 1], height[k + 1])
        
        water = 0
        for j in range(len(height)):
            
            if min(left_max[j], right_max[j]) - height[j] > 0:
                water += min(left_max[j], right_max[j]) - height[j]
        return water



        


        



        