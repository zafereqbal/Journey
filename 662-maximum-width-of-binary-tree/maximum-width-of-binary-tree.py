# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def widthOfBinaryTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        if not root:
            return 0
        
        max_width = 0
        # Store tuples of (node, position_index)
        level = [(root, 0)]
        
        while level:
            # Width is the difference between the rightmost and leftmost indices + 1
            width = level[-1][1] - level[0][1] + 1
            if width > max_width:
                max_width = width
            
            next_level = []
            # Subtract the first index of the level to keep numbers small
            base_idx = level[0][1]
            
            for node, idx in level:
                norm_idx = idx - base_idx
                if node.left:
                    next_level.append((node.left, 2 * norm_idx))
                if node.right:
                    next_level.append((node.right, 2 * norm_idx + 1))
            
            level = next_level
            
        return max_width
