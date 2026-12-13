class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        if not nums: return [-1,-1]

        def findBound(isLeft: bool) -> int:
            l, r = 0, len(nums)-1
            bound = -1
            while l <= r:
                mid = (l + r) // 2
                if nums[mid] == target:
                    bound = mid
                    if isLeft:
                        r = mid - 1
                    else: l = mid + 1
                elif nums[mid] > target:
                    r = mid - 1
                else: l = mid + 1
            return bound
        return [findBound(True), findBound(False)]