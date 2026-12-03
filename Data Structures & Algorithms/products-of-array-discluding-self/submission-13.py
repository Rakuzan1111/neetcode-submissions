class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = 0
        product = 1
        final = []
        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                product *= num
        
        if zero_count >= 2:
            return [0] * len(nums)
        elif zero_count ==  1:
            final = [0] * len(nums)
            final[nums.index(0)] = product
        else:
            for num in nums:
                if num != 0:
                    final.append(product//num)
                else:
                    final.append(product)

        return final