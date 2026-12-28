class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = Counter(t)
        countS = defaultdict(int)
        have, need = 0, len(countT)
        resLen, res, l = float("inf"), [-1,-1], 0
        for r in range(len(s)):
            countS[s[r]] += 1
            if s[r] in countT and countS[s[r]] == countT[s[r]]:
                have += 1

            while have == need:
                if (r - l + 1) < resLen:
                    resLen, res = (r - l + 1), [l, r]
                
                countS[s[l]] -= 1
                if s[l] in countT and countS[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        return s[res[0]:res[1]+1] if resLen < float("inf") else ""