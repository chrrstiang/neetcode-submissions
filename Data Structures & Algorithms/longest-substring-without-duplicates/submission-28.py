class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = defaultdict(int)
        if len(s) == 0:
            return 0
        elif len(s) == 1:
            return 1
        start = 0
        max_len = 1

        uq = set(s[0])
        last_seen[s[0]] = 0

        for i in range(1, len(s)):
            if s[i] in uq:
                start = max(start, last_seen[s[i]] + 1)
                last_seen[s[i]] = i
            else:
                last_seen[s[i]] = i
                uq.add(s[i])
            max_len = max(max_len, (i - start) + 1)
        return max_len

                