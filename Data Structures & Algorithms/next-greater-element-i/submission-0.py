class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        from collections import defaultdict

        hashMap = defaultdict(int)
        for index, value in enumerate(nums1):
            hashMap[value] = index

        stack = []
        res = [-1] * len(nums1)

        for i in range(len(nums2)):

            while stack and nums2[i] > nums2[stack[-1]]:
                j = stack.pop()
                if nums2[j] in hashMap:
                    res[hashMap[nums2[j]]] = nums2[i]
            stack.append(i)

        return res


        