class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = 1
        suffix = 1
        ans = []
        for i in range(len(nums)):
            ans.append(prefix)
            prefix *= nums[i]
        for i in range(len(nums)-1,-1,-1):
            ans[i] *= suffix
            suffix *= nums[i]
        return ans




        