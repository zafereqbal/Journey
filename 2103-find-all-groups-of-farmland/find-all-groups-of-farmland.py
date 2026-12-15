class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        rows = len(land)
        cols = len(land[0])
        result = []
        
        for r1 in range(rows):
            for c1 in range(cols):
                # Found the top-left corner of a farmland group
                if land[r1][c1] == 1:
                    r2 = r1
                    c2 = c1
                    
                    # Expand downwards to find the bottom-most row
                    while r2 + 1 < rows and land[r2 + 1][c1] == 1:
                        r2 += 1
                        
                    # Expand rightwards to find the right-most column
                    while c2 + 1 < cols and land[r1][c2 + 1] == 1:
                        c2 += 1
                        
                    # Mark all cells in this rectangle as visited (0)
                    for r in range(r1, r2 + 1):
                        for c in range(c1, c2 + 1):
                            land[r][c] = 0
                            
                    result.append([r1, c1, r2, c2])
                    
        return result
