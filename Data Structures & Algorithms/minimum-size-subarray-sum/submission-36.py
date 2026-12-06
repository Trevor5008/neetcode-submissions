class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        best, total = float("inf"), 0
        l = 0
        for r in range(len(nums)):
            total += nums[r]
            if total >= target:
                while total - nums[l] >= target:
                    total -= nums[l]
                    l += 1
                
                best = min(best, r - l + 1)
            
        return best if best < float("inf") else 0