class NumArray:

    def __init__(self, nums: List[int]):
        # [-2,0,3,-5,2,-1]
        self.nums = nums

        # [0, -2, 0, 1, -4, -2, -3]
        self.prefix = [0]
        for num in nums:
            self.prefix.append(self.prefix[-1]+num)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right+1] - self.prefix[left]
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)