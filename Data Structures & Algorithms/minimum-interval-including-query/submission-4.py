class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        ### Sort both queries and intervals ascending or descending
        ### I do it descending, so I check if the query is bigger than biggest end, if so ignore it
        ### else push to min heap all valid interevals sorted by length, so then we just assign the correct length to our query
        
        
        map_queries = [[query, index] for index, query in enumerate(queries)]
        map_queries.sort(key=lambda x: (-x[0], x[1]))
        intervals.sort(key=lambda x: (-x[1], -x[0]))
        res = [-1] * len(queries)
        heap = []
        interval_index = 0
        for query, index in map_queries:
            if query > intervals[0][1]:
                continue
            while interval_index < len(intervals) and query <= intervals[interval_index][1]:
                length = intervals[interval_index][1] - intervals[interval_index][0] + 1
                heapq.heappush(heap, (length, intervals[interval_index][0]))
                interval_index += 1
            while heap and not heap[0][1] <= query:
                heapq.heappop(heap)
            if heap:
                res[index] = heap[0][0]

        return res