class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        total = 0
        best = float("inf")
        l = 0
        for r in range(len(nums)):
            total += nums[r]
            while total - nums[l] >= target:
                total -= nums[l]
                l += 1
            if total >= target:
                best = min(best, r - l + 1)

        return best if best < float("inf") else 0