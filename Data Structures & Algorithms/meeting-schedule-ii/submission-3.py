"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        import heapq

        # sort meetings by start time
        intervals.sort(key=lambda x: x.start)

        # min heap
        heap = []
        
        for interval in intervals:

            start = interval.start
            end = interval.end
            
            if heap and start >= heap[0]:
                heapq.heappop(heap)

            heapq.heappush(heap, end)

        return len(heap)


       



        