class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        mul_b = [1]
        mul_a = [1]
        e_b = 1
        e_a = 1
        result = []
        for i in range(len(nums)-1):
            e_b = e_b*nums[i]
            e_a = e_a*nums[len(nums)-i-1]
            mul_b.append(e_b)
            mul_a.append(e_a)
        mul_a.reverse()
        for i in range(len(nums)):
            result.append(mul_b[i]*mul_a[i])
        return result

        
