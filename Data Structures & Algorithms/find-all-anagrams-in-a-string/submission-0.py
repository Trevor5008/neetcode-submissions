class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s): return []
        mapS, mapP = [0]*26, [0]*26
        res = []
        for i in range(len(p)):
            mapS[ord(s[i]) - ord('a')] += 1
            mapP[ord(p[i]) - ord('a')] += 1
        
        matches = 0
        for i in range(26):
            matches += (1 if mapS[i] == mapP[i] else 0)

        l = 0
        if matches == 26: res.append(l)
        for r in range(len(p), len(s)):
            idx = ord(s[l]) - ord('a')
            mapS[idx] -= 1
            if mapP[idx] == mapS[idx]:
                matches += 1 
            elif mapP[idx] == mapS[idx] + 1:
                matches -= 1
            l += 1 
            idx = ord(s[r]) - ord('a')
            mapS[idx] += 1
            if mapP[idx] == mapS[idx]:
                matches += 1 
            elif mapP[idx] == mapS[idx] - 1:
                matches -= 1
            if matches == 26: res.append(l)
        return res