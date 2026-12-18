class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for itr in range(0,len(nums)):
            for jtr in range(itr+1,len(nums)):
                if(nums[itr]+nums[jtr]==target):
                    return [itr,jtr]
        