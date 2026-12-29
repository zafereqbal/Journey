class Solution(object):
    def snakesAndLadders(self, board):
        """
        :type board: List[List[int]]
        :rtype: int
        """
        n = len(board)
        
        # Helper function to convert a 1-indexed square number into (row, col)
        def get_coordinates(square):
            # 0-indexed row counting from the bottom
            row_from_bottom = (square - 1) // n
            row = n - 1 - row_from_bottom
            
            # 0-indexed column from the left
            col = (square - 1) % n
            # If row_from_bottom is odd, the direction goes right-to-left
            if row_from_bottom % 2 == 1:
                col = n - 1 - col
                
            return row, col

        # Standard BFS using a list and an index pointer instead of deque
        queue = [(1, 0)]  # (current_square, moves)
        head = 0
        visited = {1}
        target = n * n

        while head < len(queue):
            curr, moves = queue[head]
            head += 1

            # Roll a 6-sided die (1 to 6)
            for dice in range(1, 7):
                next_square = curr + dice
                if next_square > target:
                    break

                r, c = get_coordinates(next_square)
                
                # If there is a snake or ladder, move to its destination
                destination = board[r][c] if board[r][c] != -1 else next_square

                # Check if we reached the final square
                if destination == target:
                    return moves + 1

                if destination not in visited:
                    visited.add(destination)
                    queue.append((destination, moves + 1))

        return -1
