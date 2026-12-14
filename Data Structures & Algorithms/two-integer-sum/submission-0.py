class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        twoSum = {}

        for i in range(len(nums)):
            if target-nums[i] in twoSum:
                return [twoSum[target-nums[i]], i]
            twoSum[nums[i]] = i
