class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        best = r
        while l <= r:
            mid = (l + r) // 2
            # 2 bananas per hour -> rate = bananas / hour
            hours = 0
            for p in piles:
                hours += math.ceil(p / mid)
            if hours <= h:
                best = min(best, mid)
                r = mid - 1
            else: l = mid + 1
        return best