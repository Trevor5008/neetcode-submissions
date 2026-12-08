class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        countS, countT = Counter(s), Counter(t)
        for char, ct in countS.items():
            if char not in countT or countT[char] != ct:
                return False
        return True