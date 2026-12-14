class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def count_upright(g):
            m, n = len(g), len(g[0])
            dp = [row[:] for row in g]
            total = 0
            
            # Traverse from second-to-last row upwards
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if g[r][c] == 1 and g[r + 1][c] == 1:
                        dp[r][c] = min(dp[r + 1][c - 1], dp[r + 1][c + 1]) + 1
                        total += dp[r][c] - 1
            return total

        # Count both standard pyramids and inverse pyramids (by flipping the grid vertically)
        return count_upright(grid) + count_upright(grid[::-1])
