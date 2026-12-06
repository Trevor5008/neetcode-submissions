class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        q, visited, mins = deque(), set(), 0
        fresh = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c, mins))
                elif grid[r][c] == 1:
                    fresh += 1

        while q:
            row, col, mins = q.popleft()
            visited.add((row, col))
            for dr, dc in [[-1,0],[1,0],[0,1],[0,-1]]:
                nr, nc = row + dr, col + dc
                if (
                    nr in range(rows) 
                    and nc in range(cols) 
                    and grid[nr][nc] == 1
                    and (nr, nc) not in visited
                ):
                    grid[nr][nc] = 2
                    q.append((nr, nc, mins + 1))
                    fresh -= 1
        print(fresh)
        return mins if fresh <= 0 else -1