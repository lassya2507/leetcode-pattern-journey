class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        seen = {} # key:value as num:frequency 
        for i in range(len(nums)):
            if nums[i] in seen:
                seen[nums[i]] += 1
            else:
                seen[nums[i]] = 1

        ordered = sorted(seen, key = seen.get, reverse = True)
        return ordered[0:k]