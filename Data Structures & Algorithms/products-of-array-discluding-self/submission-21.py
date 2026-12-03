class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        after = [1] * len(nums)
        for j in range(len(nums) - 2, -1, -1):

            after[j] = after[j+1] * nums[j+1]
        
        before = 1

        for i in range(len(after)):
            after[i] *= before
            before *= nums[i]
        return after
        
            

        