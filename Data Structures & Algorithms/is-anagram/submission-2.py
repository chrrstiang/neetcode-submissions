class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ss = {}
        tt = {}
        for ch in s:
            ss[ch] = ss.get(ch, 0) + 1
        for ch in t:
            tt[ch] = tt.get(ch, 0) + 1
        return ss == tt