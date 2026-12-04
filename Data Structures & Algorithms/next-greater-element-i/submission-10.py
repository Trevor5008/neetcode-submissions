class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        numMap = {v: i for i, v in enumerate(nums2)}
        res = [-1]*len(nums1)
        for i in range(len(nums1)):
            val = nums1[i]
            idx = numMap[val]
            for j in range(idx, len(nums2)):
                if nums2[j] > val:
                    res[i] = nums2[j]
                    break
        return res