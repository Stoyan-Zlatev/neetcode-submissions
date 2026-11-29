class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for stone in stones:
            heapq.heappush(heap, -stone)

        while len(heap) > 1:
            y,x = -heapq.heappop(heap), -heapq.heappop(heap)
            if x < y:
                heapq.heappush(heap,  x-y)
        
        return -heap[0] if heap else 0