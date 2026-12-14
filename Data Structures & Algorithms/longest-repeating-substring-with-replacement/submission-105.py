class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l = 0
        countC = {}
        max_freq = 0
        for r in range(len(s)):
            countC[s[r]] = countC.get(s[r], 0) + 1
            max_freq = max(max_freq, countC[s[r]])
            while (r - l + 1) - max_freq > k:
                countC[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        return longest
