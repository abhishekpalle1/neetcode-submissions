class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        # Count frequency of each task
        count = Counter(tasks)

        # Python has min-heap, so use negative counts to simulate max-heap
        max_heap = [-freq for freq in count.values()]
        heapq.heapify(max_heap)

        # Queue stores pairs: [remaining_count, time_when_available]
        cooldown = deque()

        time = 0

        while max_heap or cooldown:
            time += 1

            # If there is an available task, execute the most frequent one
            if max_heap:
                freq = heapq.heappop(max_heap)
                freq += 1  # because freq is negative, +1 means one task was used

                # If this task still has remaining executions,
                # put it into cooldown
                if freq != 0:
                    cooldown.append((freq, time + n))

            # If the front task has finished cooling down, add it back to heap
            if cooldown and cooldown[0][1] == time:
                ready_freq, _ = cooldown.popleft()
                heapq.heappush(max_heap, ready_freq)

        return time
        