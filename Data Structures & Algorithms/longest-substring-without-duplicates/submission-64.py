class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charMap = {}
        longest = 0
        l = 0
        for r in range(len(s)):
            if s[r] not in charMap or charMap[s[r]] < l:
                longest = max(longest, r - l + 1)
            else:
                l = charMap[s[r]] + 1 
            charMap[s[r]] = r
        return longest