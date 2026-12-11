class Solution:
    def reorganizeString(self, s: str) -> str:
        res = ""
        countC = Counter(s)
        heap = []
        for char, ct in countC.items():
            heapq.heappush(heap, (-ct, char))
        
        prev = None
        while heap or prev:
            if prev and not heap:
                return ""
            remain, char = heapq.heappop(heap)
            res += char
            remain += 1
            if prev:
                heapq.heappush(heap, prev)
                prev = None
            if remain < 0:
                prev = (remain, char)
                
        return res if len(res) == len(s) else ""