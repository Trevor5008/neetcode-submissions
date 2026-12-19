class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        cities = len(isConnected)
        provinces = 0

        def dfs(city):
            isConnected[city][city] = 0
            for nbr in range(cities):
                if (
                    nbr != city and
                    isConnected[nbr][nbr] 
                    and isConnected[nbr][city]
                ): dfs(nbr)

        for city in range(cities):
            if isConnected[city][city] == 1:
                provinces += 1
                dfs(city)
        return provinces