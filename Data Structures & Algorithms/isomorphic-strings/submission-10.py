class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        s_t, t_s = {}, {}
        for i in range(len(s)):
            c1, c2 = s[i], t[i]
            if (
                (c1 not in s_t and c2 in t_s)
                or (c1 in s_t and c2 not in t_s)
                or (c1 in s_t and s_t[c1] != c2)
            ): return False
            s_t[c1], t_s[c2] = c2, c1
        return True