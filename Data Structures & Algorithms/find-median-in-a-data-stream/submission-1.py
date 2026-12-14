class MedianFinder:

    def __init__(self):

        # I maintain two heaps. small contains the smaller half as a max heap 
        # and large contains the larger half as a min heap. After every insertion, 
        # I restore two invariants: the maximum of small must not exceed the 
        # minimum of large, and the heap sizes can differ by at most one.”

        # [1, 2, 3]
        self.small = [] # max heap
        self.large = [] # min heap 

    def addNum(self, num: int) -> None:

        # push into small first 
        heapq.heappush(self.small, -num)

        # make sure every value in small <= every value in large 
        if self.small and self.large and -self.small[0] > self.large[0]:
            value = -heapq.heappop(self.small)
            heapq.heappush(self.large, value)
        
        # balance the heaps
        if len(self.small) > len(self.large) + 1:
            value = -heapq.heappop(self.small)
            heapq.heappush(self.large, value)

        if len(self.large) > len(self.small) + 1:
            value = heapq.heappop(self.large)
            heapq.heappush(self.small, -value)


    def findMedian(self) -> float:

        # if small has more elements, median is max of small
        if len(self.small) > len(self.large):
            return -self.small[0]
        # if large has more elements, median is min of large
        elif len(self.large) > len(self.small):
            return self.large[0]
        # if both have equal size, median is the average of both roots
        else:
            return (-self.small[0] + self.large[0]) / 2 
        