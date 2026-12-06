class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        dirs = [[-1,0],[1,0],[0,1],[0,-1]]
        rows, cols = len(grid), len(grid[0])
        q, mins, fresh = deque(), 0, 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c, mins))
                elif grid[r][c] == 1:
                    fresh += 1

        while q:
            row, col, mins = q.popleft()

            for dr, dc in dirs:
                nr, nc = dr + row, dc + col
                if (
                    nr in range(rows)
                    and nc in range(cols)
                    and grid[nr][nc] == 1
                ):
                    grid[nr][nc] = 2
                    q.append((nr, nc, mins + 1))
                    fresh -= 1
        
        return mins if fresh <= 0 else -1