class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pac_visited = set()
        atl_visited = set()

        def dfs(r, c, visited):
            visited.add((r, c))
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                    if heights[nr][nc] >= heights[r][c]:
                        dfs(nr, nc, visited)

        for c in range(cols):
            dfs(0, c, pac_visited)
            dfs(rows - 1, c, atl_visited)
        for r in range(rows):
            dfs(r, 0, pac_visited)
            dfs(r, cols - 1, atl_visited)

        return [[r, c] for r, c in pac_visited.intersection(atl_visited)]