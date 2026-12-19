# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def pathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: int
        """
        # Dictionary to store {prefix_sum: frequency}
        prefix_sums = {0: 1}
        
        def dfs(node, curr_sum):
            if not node:
                return 0
            
            # 1. Update running sum
            curr_sum += node.val
            
            # 2. Check how many valid paths end at the current node
            count = prefix_sums.get(curr_sum - targetSum, 0)
            
            # 3. Record the current prefix sum before visiting children
            prefix_sums[curr_sum] = prefix_sums.get(curr_sum, 0) + 1
            
            # 4. Explore left and right subtrees
            count += dfs(node.left, curr_sum)
            count += dfs(node.right, curr_sum)
            
            # 5. Backtrack: remove current sum from map when leaving this branch
            prefix_sums[curr_sum] -= 1
            
            return count
            
        return dfs(root, 0)
