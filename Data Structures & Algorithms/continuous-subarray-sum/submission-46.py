class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        remains = {0: -1}
        runTotal = 0
        for i in range(len(nums)):
            runTotal += nums[i]
            remain = runTotal % k
            if remain in remains:
                if i - remains[remain] >= 2: 
                    return True
            else: remains[remain] = i
        return False