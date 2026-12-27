class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n, provinces = len(isConnected), 0 
        
        def dfs(city):
            if isConnected[city][city] != 1:
                return
            isConnected[city][city] = -1
            for i in range(len(isConnected[city])):
                if isConnected[city][i] == 1: dfs(i)

        for i in range(len(isConnected)):
            if isConnected[i][i] == 1:
                dfs(i)
                provinces += 1
        return provinces