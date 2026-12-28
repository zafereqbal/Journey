class Solution(object):
    def largestIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n = len(grid)
        island_areas = {}
        island_id = 2  # Start IDs at 2 to distinguish from 0 and 1
        
        def dfs(r, c, current_id):
            if r < 0 or r >= n or c < 0 or c >= n or grid[r][c] != 1:
                return 0
            grid[r][c] = current_id
            return (1 + 
                    dfs(r + 1, c, current_id) + 
                    dfs(r - 1, c, current_id) + 
                    dfs(r, c + 1, current_id) + 
                    dfs(r, c - 1, current_id))

        # Step 1: Assign unique IDs to each island and store their areas
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    island_areas[island_id] = dfs(r, c, island_id)
                    island_id += 1

        # Edge case: If no islands exist, flipping one 0 gives area 1.
        # Otherwise, start with the largest existing island (handles grids with no 0s).
        max_area = max(island_areas.values()) if island_areas else 0

        # Step 2: Check every 0 and see what happens if we flip it to 1
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    seen_islands = set()
                    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] > 1:
                            seen_islands.add(grid[nr][nc])
                    
                    # Total area = 1 (flipped cell) + areas of unique adjacent islands
                    current_area = 1 + sum(island_areas[i] for i in seen_islands)
                    max_area = max(max_area, current_area)

        return max_area
