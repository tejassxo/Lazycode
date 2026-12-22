class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda x: x[1])
        count = 0
        end = intervals[0][1]
        for start, e in intervals[1:]:
            if start >= end:
                end = e
            else:
                count +=1
        return count
        