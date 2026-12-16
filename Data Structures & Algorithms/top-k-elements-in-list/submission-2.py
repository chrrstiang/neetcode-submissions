class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = Counter(nums)

        h = []

        for num, frq in freqs.items():
            heapq.heappush(h, (frq, num))

            if len(h) > k:
                heapq.heappop(h)

        res = []

        for el in h:
            frq, num = el
            res.append(num)
        return res
            

