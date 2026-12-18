class Solution:
    def reorganizeString(self, s: str) -> str:
        countC = Counter(s)
        heap = []
        res = ""
        for char, ct in countC.items():
            heapq.heappush(heap, (-ct, char)) 

        prev = None
        while prev or heap:
            if prev and not heap:
                return ""
            ct, char = heapq.heappop(heap)
            res += char
            if prev:
                heapq.heappush(heap, prev)
                prev = None
            ct += 1
            if ct < 0:
                prev = (ct, char)
        return res