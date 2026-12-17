class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        for p in points:
            distance = math.sqrt(p[0] ** 2 + p[1] ** 2)
            heapq.heappush(h, (-distance, p))

            if len(h) > k:
                heapq.heappop(h)
        return [p for _, p in h]

