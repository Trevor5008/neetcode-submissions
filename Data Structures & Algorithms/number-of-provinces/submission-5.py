class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = set()

        def dfs(node):
            visited.add(node)
            for nei in range(n):
                if (
                    isConnected[node][nei] == 1 
                    and nei not in visited
                ): dfs(nei)
        
        count = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1
        return count