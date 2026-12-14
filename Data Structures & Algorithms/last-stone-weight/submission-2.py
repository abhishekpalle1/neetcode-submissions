class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        # create a max heap using heapify
        # pop the first heaviest
        # pop the second heaviest
        # if x < y : heappush
        # if len(heap) == 1 return heap[0]

        heap = [-stone for stone in stones]

        heapq.heapify(heap)

        while len(heap) > 1:
            first_heaviest = -heapq.heappop(heap)
            second_heaviest = -heapq.heappop(heap)

            if first_heaviest > second_heaviest:
                heapq.heappush(heap, -(first_heaviest - second_heaviest))

        if len(heap) == 1:
            return -heap[0]
        
        return 0