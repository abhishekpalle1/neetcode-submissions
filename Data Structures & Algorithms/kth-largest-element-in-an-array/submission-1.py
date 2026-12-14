class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        # implement a Min-heap of size K
        # for each num in nums: push to the heap
        # if the len(heap) > k: pop the smallest from the heap
        # left with k elements, the smallest element is the kth largest element 
        
        heap = []

        for num in nums:

            heapq.heappush(heap, num)

            if len(heap) > k:
                heapq.heappop(heap)

        return heap[0]


        