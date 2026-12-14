class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        heap = [-stone for stone in stones]

        heapq.heapify(heap)

        while len(heap) > 1:
            first_heaviest = -heapq.heappop(heap)
            second_heaviest = -heapq.heappop(heap)

            if first_heaviest > second_heaviest:
                heapq.heappush(heap, -(first_heaviest - second_heaviest))
        
        return -heap[0] if len(heap) == 1 else 0