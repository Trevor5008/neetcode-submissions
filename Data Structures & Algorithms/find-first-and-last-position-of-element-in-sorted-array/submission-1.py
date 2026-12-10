class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        res = [-1,-1]
        for i in range(len(nums)):
            print(i)
            if nums[i] == target:
                res[0] = i
                print(f"res[0] = {i}")
                for j in range(i, len(nums)):
                    if nums[j] == target:
                        res[1] = j
                break
        return res