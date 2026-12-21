class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        countMap = {}
        longest = 0
        l = 0
        max_f = 0
        for r in range(len(s)):
            countMap[s[r]] = countMap.get(s[r], 0) + 1
            max_f = max(max_f, countMap[s[r]])
            while (r - l + 1) - k > max_f:
                countMap[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        return longest