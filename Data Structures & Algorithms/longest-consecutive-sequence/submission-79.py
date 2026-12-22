class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest, l = 0, 0
        valSet = set()
        length = 1
        for val in nums:
            valSet.add(val)
        for val in valSet:
            if val - 1 not in valSet:
                length = 1
                curr = val
                while curr + 1 in valSet:
                    length += 1
                    curr += 1
                longest = max(longest, length)
        return longest