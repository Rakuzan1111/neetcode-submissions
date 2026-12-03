class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)   
        longest_current = 0
        longest_now = 0
        for n in numSet:
            if n-1 not in numSet:
                
                longest_now += 1
                while n + 1 in numSet:
                    longest_now += 1
                    n += 1
                longest_current = max(longest_now, longest_current)
            longest_now = 0
        return longest_current



        
                    



        