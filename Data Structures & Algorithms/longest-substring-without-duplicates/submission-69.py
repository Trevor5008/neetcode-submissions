class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charMap = {}
        best, l = 0, 0
        for r in range(len(s)):
            if s[r] not in charMap or charMap[s[r]] < l:
                print(f"recalculating best b/n {l} and {r}")
                best = max(best, r - l + 1)
            else:
                l = charMap[s[r]] + 1  
            charMap[s[r]] = r
        return best