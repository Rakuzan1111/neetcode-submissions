class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        current = ""
        best = 0
        l = 0

        for r in range(len(s)):
            if s[r] not in current:
                current += s[r]
            else:
                current += s[r]
                
                
                while s[l] != s[r]:
                    l += 1
                    current = current[1:]
                l += 1
                current = current[1:]
            
            
            best = max(best, len(current))
            
        return best

