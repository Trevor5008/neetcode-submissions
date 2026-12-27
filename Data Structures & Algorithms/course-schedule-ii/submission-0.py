class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for crs in prerequisites:
            adj[crs[1]].append(crs[0])
            indegree[crs[0]] += 1

        q = deque(v for v in range(numCourses) if indegree[v] == 0)
        order = []

        while q:
            u = q.popleft()
            order.append(u)
            for v in adj[u]:
                indegree[v] -= 1
                if indegree[v] == 0:
                    q.append(v)
        return order if len(order) == numCourses else []