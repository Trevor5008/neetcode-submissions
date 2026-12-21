class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = Counter(t)
        countS = defaultdict(int)
        have, need = 0, len(countT)
        l = 0
        best = float("inf")
        res = ""
        for r in range(len(s)):
            countS[s[r]] = countS.get(s[r], 0) + 1
            if s[r] in countT and countS[s[r]] == countT[s[r]]:
                have += 1
            while have == need:
                if (r - l + 1) < best:
                    best = min(best, r - l + 1)
                    res = s[l:r+1]
                countS[s[l]] -= 1
                if s[l] in countT and countS[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        return res if best != float("inf") else ""