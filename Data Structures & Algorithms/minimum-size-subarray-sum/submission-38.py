class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        best, total = float("inf"), 0
        l, r = 0, 0
        while total <= target and r < len(nums):
            total += nums[r]
            while total >= target and l <= r:
                best = min(best, r - l + 1)
                total -= nums[l]
                l += 1
            r += 1

            
        return best if best < float("inf") else 0