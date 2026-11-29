class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # the thing is we don't really care which char we are dealing with
        # just keep the most freq count in a heap, and add to a queue the time you can use it again. When  it time's come we bring it back to heap where it is processed later
        count = Counter(tasks)
        max_heap = [-count for count in count.values()]
        heapq.heapify(max_heap)
        time = 0
        q = deque() # pairs of [-count, idleTime]

        while max_heap or q:
            time += 1

            if max_heap:
                cnt = 1 + heapq.heappop(max_heap)
                if cnt:
                    q.append([cnt, time + n])
            if q and q[0][1] == time:
                heapq.heappush(max_heap, q.popleft()[0])
        
        return time