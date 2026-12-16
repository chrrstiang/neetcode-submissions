class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = Counter(s)
        h = []
        prev = None

        for ch, frq in freq.items():
            heapq.heappush(h, (-frq, ch))
        
        max_c, max_ch = h[0]
        res = ""

        if abs(max_c) > (len(s) + 1) // 2:
            return res
        
        while h:
            frq, ch = heapq.heappop(h)
            res += ch
            frq += 1
            if prev and prev[0] < 0:
                heapq.heappush(h, prev)
            prev = (frq, ch)
        return res
