class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()                       # sort by start
        ans = []
        for start, end in intervals:
            if ans and start <= ans[-1][1]:    # overlaps the last merged one
                ans[-1][1] = max(ans[-1][1], end)   # stretch it
            else:
                ans.append([start, end])       # no overlap: start a new one
        return ans