class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        high = max(piles)
        low = 1
        lowest = high
        
        while low <= high:
            mid = (high + low) // 2
            hours = 0
            for pile in piles:
                hours += -(-pile // mid)
            
            if hours <= h:
                lowest = mid
                high = mid - 1
            else:
                low = mid + 1
                
                
            
            
        
        return lowest




        