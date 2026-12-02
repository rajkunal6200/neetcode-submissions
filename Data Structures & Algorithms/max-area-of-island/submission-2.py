from collections import deque
from typing import List

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
            
        rows = len(grid)
        cols = len(grid[0])
        max_area = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def bfs(r: int, c: int) -> int:
            queue = deque([(r, c)])
            grid[r][c] = 0  
            area = 1

            while queue:
                curr_r, curr_c = queue.popleft()

                for dr, dc in directions:
                    nr = curr_r + dr
                    nc = curr_c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        area += 1
                        queue.append((nr, nc))

            return area

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    max_area = max(max_area, bfs(r, c))

        return max_area
