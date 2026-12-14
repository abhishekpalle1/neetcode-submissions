class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # numbers = [1,3,4,5,7,10,11], target = 9
        l = 0
        r = len(numbers) - 1 

        while l < r:
            if numbers[l] + numbers[r] > target:
                r -= 1
            if numbers[l] + numbers[r] < target:
                l += 1
            if numbers[l] + numbers[r] == target:
                return [l+1, r+1]



        