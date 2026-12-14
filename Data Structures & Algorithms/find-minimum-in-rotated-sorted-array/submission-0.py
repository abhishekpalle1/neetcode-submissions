class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        # [1,2,3,4,5,6]
        # [6,1,2,3,4,5]
        # [5,6,1,2,3,4]
        # [4,5,6,1,2,3]
        # [3,4,5,6,1,2]
        # [2,3,4,5,6,1]

        left = 0
        right = len(nums) - 1
        
        while left < right:
            mid = left + (right - left) // 2
            
            # Minimum is in the right half
            if nums[mid] > nums[right]:
                left = mid + 1
            # Minimum is at mid or in the left half
            else:
                right = mid
                
        return nums[left]
