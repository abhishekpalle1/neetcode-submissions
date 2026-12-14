class KthLargest:

    def __init__(self, k: int, nums: List[int]):

        self.k = k
        self.heap = []

        # Keep only the k largest elements in the min-heap
        for num in nums:
            heapq.heappush(self.heap, num)

            # If heap has more than k elements, remove the smallest
            if len(self.heap) > k:
                heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        # Add the new stream value
        heapq.heappush(self.heap, val)

        # Maintain heap size k
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)

        # The smallest among the k largest is the kth largest
        return self.heap[0]



        
