class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        cities = len(isConnected)
        visited = [False] * cities
        provinces = 0

        def dfs(city):
            visited[city] = True
            for nbr in range(cities):
                if (
                    isConnected[nbr][city] == 1
                    and visited[nbr] == False
                ): dfs(nbr)

        for city in range(cities):
            if visited[city] == False:
                provinces += 1
                dfs(city)
        return provinces