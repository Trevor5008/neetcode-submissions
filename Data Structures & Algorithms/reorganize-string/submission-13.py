class Solution:
    def reorganizeString(self, s: str) -> str:
        countC = Counter(s)
        heap, res = [], ""

        for char, ct in countC.items():
            heapq.heappush(heap, (-ct, char))
        
        prev = None
        while prev or heap:
            if prev and not heap:
                return ""
            remain, char = heapq.heappop(heap)
            res += char
            if prev:
                heapq.heappush(heap, prev) 
                prev = None
            remain += 1
            if remain < 0:
                prev = (remain, char)
        return res