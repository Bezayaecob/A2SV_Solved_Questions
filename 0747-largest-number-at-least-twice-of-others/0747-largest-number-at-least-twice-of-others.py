class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        largest=max(nums)
        index=nums.index(largest)
        for i in range(len(nums)):
            if i ==index:
                continue
            if largest < 2*nums[i]:
                return -1 
        return index

        