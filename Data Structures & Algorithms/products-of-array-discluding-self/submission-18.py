class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        before =  [nums[0]] * len(nums)
        after = [1] * len(nums)
        for j in range(len(nums) - 2, -1, -1):

            after[j] = after[j+1] * nums[j+1]
        for i in range(1, len(nums)):
            
            before[i] = before[i-1] * nums[i]
            
            if i < len(after):
                after[i] *= before[i-1]
        
        
            
         
        return after
            

        