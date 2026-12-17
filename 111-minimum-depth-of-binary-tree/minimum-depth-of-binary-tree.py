# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def minDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        # Base case: empty tree has depth 0
        if not root:
            return 0
        
        # If left subtree is missing, recur on right subtree
        if not root.left:
            return 1 + self.minDepth(root.right)
        
        # If right subtree is missing, recur on left subtree
        if not root.right:
            return 1 + self.minDepth(root.left)
        
        # If both children exist, take the minimum of both sides
        return 1 + min(self.minDepth(root.left), self.minDepth(root.right))
