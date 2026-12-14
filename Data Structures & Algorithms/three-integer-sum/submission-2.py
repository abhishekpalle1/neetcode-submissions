class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        # Input 
        # [-1,0,1,2,-1,-4]

        # Sort
        # [-4,-1,-1,0,1,2]

        res = set()
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0:
                break

            l = i + 1
            r = len(nums) - 1 
            target = -nums[i]

            while l < r:
                curSum = nums[l] + nums[r]
                if curSum < target:
                    l += 1 
                elif curSum > target:
                    r -= 1
                else:
                    res.add((nums[i], nums[l], nums[r]))
                    l += 1 
                    r -= 1 

        return [list(item) for item in res]