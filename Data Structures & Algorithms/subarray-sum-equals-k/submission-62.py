class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSums, total = {0:1}, 0
        currSum, l = 0, 0
        for r in range(len(nums)):
            currSum += nums[r]
            total += prefixSums.get(currSum - k, 0)
            prefixSums[currSum] = prefixSums.get(currSum, 0) + 1
        return total