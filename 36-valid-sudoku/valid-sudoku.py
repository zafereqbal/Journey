class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                
                # Skip empty cells
                if val == '.':
                    continue
                
                # Calculate index (0 to 8) for the 3x3 sub-box
                box_idx = (r // 3) * 3 + (c // 3)
                
                # Check for duplicates
                if val in rows[r] or val in cols[c] or val in boxes[box_idx]:
                    return False
                
                # Record the digit
                rows[r].add(val)
                cols[c].add(val)
                boxes[box_idx].add(val)
                
        return True
