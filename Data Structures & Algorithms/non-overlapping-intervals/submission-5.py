class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # [0,8] [1,2] [3,4]
        intervals.sort(key=lambda x: (x[0], x[1]))
        prev = 0
        res = 0
        for i in range(1, len(intervals)):
            start, end = intervals[i]
            prev_start, prev_end = intervals[prev]
            if start < prev_end:
                res += 1
                if end < prev_end:
                    prev = i
            else:
                prev = i

        return res