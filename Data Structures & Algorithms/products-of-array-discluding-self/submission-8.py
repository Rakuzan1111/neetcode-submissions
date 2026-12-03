class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        map = {0: 0}
        product = 1
        final = []
        for num in nums:
            if num == 0:
                map[0] += 1
            else:
                product *= num
        
        if map[0] >= 2:
            return [0] * len(nums)
        elif map[0] == 1:
            final = [0] * len(nums)
            final[nums.index(0)] = product
        else:
            for num in nums:
                if num != 0:
                    final.append(product//num)
                else:
                    final.append(product)

        return final