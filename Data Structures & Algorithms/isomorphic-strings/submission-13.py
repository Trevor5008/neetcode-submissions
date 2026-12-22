class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        s_t, t_s = {}, {}
        for i in range(len(s)):
            if (
                s[i] not in s_t
                and t[i] not in t_s
            ):
                s_t[s[i]] = t[i]
                t_s[t[i]] = s[i]
            else:
                if (
                    s[i] not in s_t
                    or t[i] not in t_s
                    or s_t[s[i]] != t[i]
                    or t_s[t[i]] != s[i]
                ): return False
        return True