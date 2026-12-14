class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        twoSum = {}
        for index, num in enumerate(nums):
            if target-num in twoSum:
                return [twoSum.get(target-num), index]
            twoSum[num] = index