class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        current = s2[:len(s1)]
        map_s1 = {}
        for s in s1:
            if s in map_s1:
                map_s1[s] += 1
            else:
                map_s1[s] = 1
        print(map_s1)

        map_s2 = {}
        for char in current:
            
            if char in map_s2:
                map_s2[char] += 1
            else:
                map_s2[char] = 1
        if map_s1 == map_s2:
            return True

        
        for r in range(len(s1), len(s2)):
            print(map_s2, r)
            if s2[r] in map_s2:
                map_s2[s2[r]] += 1
            else:
                map_s2[s2[r]] = 1
            
            if s2[l] in map_s2 and map_s2[s2[l]] == 1:
                del map_s2[s2[l]]
            elif s2[l] in map_s2:
                map_s2[s2[l]] -= 1
            l += 1
            
            if map_s1 == map_s2:
                return True
        return False
            

            
