class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        count=1
        maxx=1
        for i in range(1,len(nums)):
            if nums[i] > nums[i-1]:
                count+=1
            else:
                count=1
            maxx=max(count,maxx)
        return maxx
        