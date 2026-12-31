class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) - 1
        lowest = nums[-1]

        while low <= high:
            mid = (high + low) // 2
            print(mid)
            
            if nums[mid] <= lowest:
                lowest = nums[mid]
                high = mid - 1
            else:
                low = mid + 1
        return lowest
