class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        for s in strs:
            sort = str(sorted(s))
            if not sort in hashMap:
                hashMap[sort] = [s]
            else:
                hashMap[sort].append(s)
        
        return list(hashMap.values())