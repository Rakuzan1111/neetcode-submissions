class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        result = []
        curr = {}
        
        for r in range(0, k):
            curr[nums[r]] = 1 + curr.get(nums[r], 0)
        
        
        result.append(max(curr.keys()))

        for r in range(k, len(nums)):
            

            
            curr[nums[r]] = 1 + curr.get(nums[r], 0)
            
            curr[nums[l]] -= 1
            if curr[nums[l]] == 0:
                del curr[nums[l]]
            l += 1

            
           
            
            result.append(max(curr.keys()))
        return result
            

            