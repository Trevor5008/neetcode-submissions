class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        if not nums: return [-1,-1]
        l, r = 0, len(nums)-1
        l_bound = -1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] >= target:
                if nums[mid] == target:
                    l_bound = mid
                r = mid - 1
            else: l = mid + 1
        if l_bound == -1: return [-1,-1]
        l, r = l_bound, len(nums)-1
        r_bound = -1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] <= target:
                if nums[mid] == target:
                    r_bound = mid
                l = mid + 1
            else: r = mid - 1
        return [l_bound, r_bound]