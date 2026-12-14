class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        # for each point - distance from origin ( x * x + y * y )
        # add (distance, point) to the max-heap of size k
        # when len(heap) > k; pop the largest element 

        heap = []

        for point in points:

            distance = point[0] * point[0] + point[1] * point[1]

            heapq.heappush(heap, [-distance, point])

            if len(heap) > k:
                heapq.heappop(heap)

        return [point for distance, point in heap]


         