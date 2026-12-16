class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sints = sorted(intervals)
        res = [sints[0]]

        for start, end in sints[1:]:
            if start <= res[-1][1]:
                res[-1][1] = max(end, res[-1][1])
            else:
                res.append([start, end])
        return res

            