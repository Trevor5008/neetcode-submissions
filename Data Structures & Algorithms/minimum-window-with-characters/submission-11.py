class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""
        count_t = Counter(t)
        count_s = defaultdict(int)
        have, need = 0, len(count_t)
        res, resLen, l = [-1,-1], float("inf"), 0
        for r in range(len(s)):
            c = s[r]
            count_s[c] += 1
            if c in count_t and count_s[c] == count_t[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resLen:
                    resLen = (r - l + 1)
                    res[0], res[1] = l, r
                count_s[s[l]] -= 1
                if s[l] in count_t and count_s[s[l]] < count_t[s[l]]:
                    have -= 1
                l += 1
        return s[res[0]:res[1]+1] if res[0] != -1 else ""