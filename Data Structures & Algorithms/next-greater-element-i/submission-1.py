class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        hashMap = {}
        for index, value in enumerate(nums1):
            hashMap[value] = index

        res = [-1] * len(nums1)
        stack = []

        for i in range(len(nums2)):

            while stack and nums2[i] > stack[-1]:
                num = stack.pop()
                if num in hashMap:
                    res[hashMap[num]] = nums2[i]

            stack.append(nums2[i])

        return res