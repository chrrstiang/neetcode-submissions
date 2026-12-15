class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = ((0, 1), (0, -1), (-1, 0), (1, 0))
        queue = deque([])
        def bfs(grid, q):
            if not q:
                return 0
            mins = -1
            while q:
                for _ in range (len(q)):
                    r, c = q.popleft()

                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if nr >= 0 and nr < rows and nc >= 0 and nc < cols and grid[nr][nc] == 1:
                            grid[nr][nc] = 2
                            q.append((nr, nc))
                mins += 1
            return mins

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    queue.append((i, j))
        minutes = bfs(grid, queue)
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return -1
        return minutes